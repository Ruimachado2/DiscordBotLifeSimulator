"""
The Discord client: the bot object, the poll scheduler (and closing
menu votes on time), and what happens when it connects (restoring an open
poll or menu vote after a restart). Scheduled jobs and the restore run
for every game, one server at a time.
"""

import traceback
from datetime import UTC, datetime, timedelta

import discord
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from discord.ext import commands

import database
import engine
from events import EVENTS

from .cycle import tick
from .epitaph import EpitaphView, pending_epitaph
from .games import GameTree
from .menus import MENU_KINDS, MenuView, close_menu, menu_due, menu_open, saved_options
from .recap import post_weekly_recap
from .schedule import RECAP_DAY, RECAP_HOUR, is_change_over
from .views import VotingView

intents = discord.Intents.default()


# Nothing the bot posts may ping everyone, here or a role, whatever a
# nickname or a life's name says. Single players can still be pinged (hexes,
# tokens earned).
bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    tree_cls=GameTree,
    allowed_mentions=discord.AllowedMentions(everyone=False, roles=False, replied_user=False),
)


scheduler = AsyncIOScheduler()


restored = False


async def for_every_game(job, *args):
    """
    Run job(*args) once for each game, with that game chosen. A problem
    in one server's game is printed and doesn't stop the others.
    """

    for game_id in database.list_games():
        with database.game(game_id):
            try:
                await job(*args)

            except Exception:
                print(f"Game {game_id}: {job.__name__} failed")
                traceback.print_exc()


async def poll_tick():
    """Runs on every hour, for every game (see game_poll_tick)."""

    await for_every_game(game_poll_tick)


async def game_poll_tick():
    """
    An open poll closes at its own time (set when it was posted, so a
    /pace change only affects the next poll); with no poll open, the
    next one is posted on a change-over hour.
    """

    now = datetime.now().astimezone()
    state = database.get_game_state()

    for kind in MENU_KINDS:
        if menu_due(state, kind):
            # In case the menu vote's own closing job was lost.
            await close_menu_now(kind)

    if state["active"] and state["ends_at"]:
        # A little slack: the job can run a moment before the hour.
        due = datetime.fromisoformat(state["ends_at"]) <= now + timedelta(minutes=1)
    else:
        due = is_change_over(now, state)

    if not due:
        return

    try:
        await tick(bot)

    except discord.HTTPException as error:
        print(f"Could not run the poll change-over: {error}")


async def close_menu_now(kind):
    """Close the current game's menu vote."""

    try:
        await close_menu(bot, kind)

    except discord.HTTPException as error:
        print(f"Could not close the {kind} vote: {error}")


async def run_close_menu(game_id, kind):
    """The scheduled job: close one game's menu vote."""

    with database.game(game_id):
        await close_menu_now(kind)


def schedule_menu_close(game_id, kind, when):
    """
    Close a game's menu vote at its time (one job per game and kind; a
    new vote replaces it).
    """

    scheduler.add_job(
        run_close_menu,
        "date",
        run_date=when,
        args=[game_id, kind],
        id=f"{game_id}_{kind}_close",
        replace_existing=True,
    )


async def weekly_recap():
    """Post the week's recap in every game (see game.recap)."""

    await for_every_game(game_weekly_recap)


async def game_weekly_recap():
    try:
        await post_weekly_recap(bot)

    except discord.HTTPException as error:
        print(f"Could not post the weekly recap: {error}")


def schedule_ticks():
    """
    Check for a poll change-over at the top of every hour. Which hours
    count is worked out then (see poll_tick), so /pace and crazy days
    need no rescheduling.
    """

    scheduler.add_job(poll_tick, "cron", minute=0, id="poll_tick", replace_existing=True)


async def restore_games():
    """Restore every game's buttons after a restart."""

    await for_every_game(restore_active_poll)


async def restore_active_poll():
    """Restore a game's voting buttons after a restart, and catch up if late."""

    state = database.get_game_state()
    pending = pending_epitaph()

    if pending and state["epitaph_message"]:
        bot.add_view(
            EpitaphView(pending["life"], pending["options"]), message_id=state["epitaph_message"]
        )

    for kind in MENU_KINDS:
        if menu_open(state, kind):
            await restore_menu(state, kind)

    if not state["active"]:
        return

    event = next((e for e in EVENTS if e["id"] == state["current_event"]), None)

    if event is None:
        return

    character = database.get_character()
    day = character["day"]

    try:
        channel = await bot.fetch_channel(state["channel_id"])

        await channel.fetch_message(state["message_id"])

        # Re-register persistent buttons (no-vote events have none).
        if not event.get("no_vote"):
            bot.add_view(
                VotingView(engine.personalise_event(event, character), day, character),
                message_id=state["message_id"],
            )

        # The bot was off when the poll should have closed: catch up.
        end_time = datetime.fromisoformat(state["ends_at"])

        if end_time <= datetime.now(UTC):
            await tick(bot)

        print("Active poll restored.")

    except (discord.HTTPException, TypeError) as error:
        print(f"Could not restore poll: {error}")


async def restore_menu(state, kind):
    """Give an open menu vote its buttons back, and close it on time."""

    if menu_due(state, kind):
        await close_menu_now(kind)
        return

    if state[f"{kind}_message"]:
        options = saved_options(state, kind, database.get_character())
        bot.add_view(
            MenuView(kind, state[f"{kind}_visit"], options), message_id=state[f"{kind}_message"]
        )

    schedule_menu_close(
        database.current_game(), kind, datetime.fromisoformat(state[f"{kind}_ends_at"])
    )
    print(f"Open {kind} vote restored.")


@bot.event
async def on_ready():
    global restored

    print(f"Logged in as {bot.user}")

    if not restored:
        await bot.tree.sync()

        await restore_games()

        restored = True

    if not scheduler.running:
        schedule_ticks()
        scheduler.add_job(
            weekly_recap,
            "cron",
            day_of_week=RECAP_DAY,
            hour=RECAP_HOUR,
            minute=0,
            id="weekly_recap",
            replace_existing=True,
        )
        scheduler.start()

        print("Poll scheduler started.")
