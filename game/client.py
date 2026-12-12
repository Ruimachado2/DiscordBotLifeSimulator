"""
The Discord client: the bot object, the poll scheduler (and closing
the shop on time), and what happens when it connects (restoring an open
poll or shop after a restart).
"""

from datetime import UTC, datetime, timedelta

import discord
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from discord.ext import commands

import database
import engine
from events import EVENTS

from .cycle import tick
from .epitaph import EpitaphView, pending_epitaph
from .recap import post_weekly_recap
from .schedule import RECAP_DAY, RECAP_HOUR, is_change_over
from .shop import ShopView, close_shop, saved_options, shop_due, shop_open
from .views import VotingView

intents = discord.Intents.default()


bot = commands.Bot(command_prefix="!", intents=intents)


scheduler = AsyncIOScheduler()


restored = False


async def poll_tick():
    """
    Runs on every hour. An open poll closes at its own time (set when it
    was posted, so a /pace change only affects the next poll); with no
    poll open, the next one is posted on a change-over hour.
    """

    now = datetime.now().astimezone()
    state = database.get_game_state()

    if shop_due(state):
        # In case the shop's own closing job was lost.
        await run_close_shop()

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


async def run_close_shop():
    try:
        await close_shop(bot)

    except discord.HTTPException as error:
        print(f"Could not close the shop: {error}")


def schedule_shop_close(when):
    """Close the shop poll at its time (one job; a new shop replaces it)."""

    scheduler.add_job(run_close_shop, "date", run_date=when, id="shop_close", replace_existing=True)


async def weekly_recap():
    """Post the week's recap (see game.recap)."""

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


async def restore_active_poll():
    """Restore voting buttons after a restart, and catch up if late."""

    state = database.get_game_state()
    pending = pending_epitaph()

    if pending and state["epitaph_message"]:
        bot.add_view(
            EpitaphView(pending["life"], pending["options"]), message_id=state["epitaph_message"]
        )

    if shop_open(state):
        await restore_shop(state)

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
                VotingView(engine.personalise(event, character), day, character),
                message_id=state["message_id"],
            )

        # The bot was off when the poll should have closed: catch up.
        end_time = datetime.fromisoformat(state["ends_at"])

        if end_time <= datetime.now(UTC):
            await tick(bot)

        print("Active poll restored.")

    except (discord.HTTPException, TypeError) as error:
        print(f"Could not restore poll: {error}")


async def restore_shop(state):
    """Give an open shop poll its buttons back, and close it on time."""

    if shop_due(state):
        await run_close_shop()
        return

    if state["shop_message"]:
        options = saved_options(state, database.get_character())
        bot.add_view(ShopView(state["shop_visit"], options), message_id=state["shop_message"])

    schedule_shop_close(datetime.fromisoformat(state["shop_ends_at"]))
    print("Open shop restored.")


@bot.event
async def on_ready():
    global restored

    print(f"Logged in as {bot.user}")

    if not restored:
        await bot.tree.sync()

        await restore_active_poll()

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
