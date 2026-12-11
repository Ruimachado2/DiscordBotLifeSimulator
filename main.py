import os
import discord

from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime, timezone

import database
import engine
import game
from events import EVENTS


load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

scheduler = AsyncIOScheduler()
restored = False


async def poll_tick():
    """Close the open poll and post the next one (see game.tick)."""

    try:
        await game.tick(bot)

    except discord.HTTPException as error:
        print(f"Could not run the poll change-over: {error}")


def schedule_ticks():
    """(Re)schedule the poll change-overs for the current pace."""

    pace = database.get_game_state()["pace"] or 1

    scheduler.add_job(
        poll_tick,
        "cron",
        hour=",".join(str(h) for h in game.poll_hours(pace)),
        minute=0,
        id="poll_tick",
        replace_existing=True
    )


async def restore_active_poll():
    """Restore voting buttons after a restart, and catch up if late."""

    state = database.get_game_state()
    pending = game.pending_epitaph()

    if pending and state["epitaph_message"]:
        bot.add_view(
            game.EpitaphView(pending["life"], pending["options"]),
            message_id=state["epitaph_message"]
        )

    if not state["active"]:
        return

    event = next(
        (e for e in EVENTS if e["id"] == state["current_event"]),
        None
    )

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
                game.VotingView(
                    engine.personalise(event, character), day, character
                ),
                message_id=state["message_id"]
            )

        # The bot was off when the poll should have closed: catch up.
        end_time = datetime.fromisoformat(state["ends_at"])

        if end_time <= datetime.now(timezone.utc):
            await game.tick(bot)

        print("Active poll restored.")

    except (discord.HTTPException, TypeError) as error:
        print(f"Could not restore poll: {error}")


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
        scheduler.start()

        print("Poll scheduler started.")


# -----------------------------------
# START GAME
# -----------------------------------

@bot.tree.command(
    name="start",
    description="Start the shared life simulator."
)
@app_commands.describe(
    name="Optional: a name for this life",
    image="Optional: a picture or GIF for this life",
    image_url="Optional: a link to a picture or GIF instead",
)
@app_commands.checks.has_permissions(administrator=True)
async def start(
    interaction: discord.Interaction,
    name: str = None,
    image: discord.Attachment = None,
    image_url: str = None,
):

    state = database.get_game_state()

    if state["active"]:
        await interaction.response.send_message(
            "A voting session is already active!",
            ephemeral=True
        )
        return

    new = not database.get_character()["alive"]

    # Saving an uploaded picture can take a moment.
    await interaction.response.defer()

    if new and game.pending_epitaph():
        await game.settle_epitaph(bot)

    legacy = engine.new_life() if new else None

    error = await game.set_life_identity(name, image, image_url)

    if error:
        await interaction.followup.send(f"⚠️ {error}", ephemeral=True)

    character = database.get_character()
    life = engine.life_name(character)

    if new:
        message = (
            f"👶 A new life begins: **{life}**! The community has a fresh "
            "16-year-old to look after."
        )

        if legacy:
            message += " " + game.legacy_text(legacy)

        if not character["life_name"]:
            message += ("\nAn admin can give this life a name and picture "
                        "with `/name`.")
    else:
        message = f"Starting a new day in the life of **{life}**!"

    await interaction.followup.send(message)

    success = await game.start_day(
        bot,
        interaction.channel
    )

    if not success:
        return


# -----------------------------------
# CHARACTER STATUS
# -----------------------------------

@bot.tree.command(
    name="status",
    description="Check the character's current statistics."
)
async def status(interaction: discord.Interaction):

    character = database.get_character()

    embed = discord.Embed(
        title="📊 Character Status",
        color=discord.Color.blue()
    )

    embed.description = (
        f"**Age:** {character['age']} years old "
        f"({engine.stage_name(character['age'])})\n"
        f"**Day:** {character['day']}"
    )

    if not character["alive"]:
        embed.description += (
            f"\n\n🪦 **Deceased:** {character['cause_of_death']}. "
            "An admin can use /start to begin a new life."
        )

    embed.add_field(
        name="Statistics",
        value=game.status_text(character),
        inline=False
    )

    unlocked = [
        engine.ACHIEVEMENTS_BY_ID[a] for a in database.get_unlocked()
        if a in engine.ACHIEVEMENTS_BY_ID
    ]

    embed.add_field(
        name=f"🏆 Achievements ({len(unlocked)} of "
             f"{len(engine.ACHIEVEMENTS)})",
        value=", ".join(a["name"] for a in unlocked) or "None yet",
        inline=False
    )

    footer = []

    if character["vote_streak"]:
        footer.append(f"Turnout streak: {character['vote_streak']} day(s)")

    pace = database.get_game_state()["pace"] or 1
    footer.append(f"{pace} poll(s) a day")
    embed.set_footer(text=" • ".join(footer))

    await interaction.response.send_message(
        **game.dress_embed(embed, character)
    )


# -----------------------------------
# VOTERS
# -----------------------------------

@bot.tree.command(
    name="voters",
    description="Who has been shaping this life: the voter leaderboard."
)
async def voters(interaction: discord.Interaction):

    stats = sorted(database.get_voter_stats(),
                   key=lambda row: (-row["backed_winner"], -row["days"]))

    if not stats:
        await interaction.response.send_message(
            "Nobody has voted in this life yet!"
        )
        return

    character = database.get_character()
    embed = discord.Embed(
        title=f"🗳️ Voters in the life of {engine.life_name(character)}",
        description="\n".join(
            f"**{row['name'] or 'Someone'}**: {row['days']} days voted, "
            f"{row['backed_winner']} winning picks"
            + (f", {row['deadly']} deadly" if row["deadly"] else "")
            + (f", {row['lucky']} 🍀" if row["lucky"] else "")
            + (f", {row['jinxed']} 💀" if row["jinxed"] else "")
            for row in stats[:15]
        ),
        color=discord.Color.blue()
    )

    awards = engine.voter_awards(stats)

    if awards:
        embed.add_field(
            name="🏅 Awards so far",
            value="\n".join(f"{title}: **{name}**"
                            for title, name, _ in awards),
            inline=False
        )

    await interaction.response.send_message(embed=embed)


# -----------------------------------
# PACE
# -----------------------------------

@bot.tree.command(
    name="pace",
    description="How many polls a day (each poll is one day of the life)."
)
@app_commands.describe(polls_per_day="1 to 4 polls a day")
@app_commands.choices(polls_per_day=[
    app_commands.Choice(name=f"{n} a day", value=n) for n in game.PACES
])
@app_commands.checks.has_permissions(administrator=True)
async def pace(interaction: discord.Interaction,
               polls_per_day: app_commands.Choice[int]):

    database.update_game_state(pace=polls_per_day.value)
    schedule_ticks()

    hours = ", ".join(f"{h:02d}:00" for h in game.poll_hours(
        polls_per_day.value))

    await interaction.response.send_message(
        f"⏱️ Now **{polls_per_day.value} poll(s) a day**, changing over at "
        f"{hours}. The open poll keeps its closing time."
    )


# -----------------------------------
# NAME AND PICTURE
# -----------------------------------

@bot.tree.command(
    name="name",
    description="Give the current life a name and a picture or GIF."
)
@app_commands.describe(
    name="A name for this life",
    image="A picture or GIF for this life",
    image_url="A link to a picture or GIF instead of uploading one",
)
@app_commands.checks.has_permissions(administrator=True)
async def name(
    interaction: discord.Interaction,
    name: str = None,
    image: discord.Attachment = None,
    image_url: str = None,
):

    if name is None and image is None and not image_url:
        await interaction.response.send_message(
            "Give a name, a picture, or both.", ephemeral=True
        )
        return

    await interaction.response.defer()
    error = await game.set_life_identity(name, image, image_url)

    if error:
        await interaction.followup.send(f"⚠️ {error}", ephemeral=True)
        return

    character = database.get_character()
    embed = discord.Embed(
        title=f"✨ Meet {engine.life_name(character)}",
        description="This life has a new name and look.",
        color=discord.Color.teal()
    )

    await interaction.followup.send(
        **game.dress_embed(embed, character, large=True)
    )


# -----------------------------------
# HALL OF PAST LIVES
# -----------------------------------

@bot.tree.command(
    name="hall",
    description="The hall of past lives: the best scores so far."
)
async def hall(interaction: discord.Interaction):

    lives = database.get_lives(order="score", limit=10)

    if not lives:
        await interaction.response.send_message(
            "No life has ended yet. The hall is empty!"
        )
        return

    embed = discord.Embed(
        title="🏛️ Hall of Past Lives",
        color=discord.Color.gold()
    )

    for rank, life in enumerate(lives, start=1):
        names = ", ".join(
            engine.ACHIEVEMENTS_BY_ID[a]["name"]
            for a in life["achievements"] if a in engine.ACHIEVEMENTS_BY_ID
        )
        title = life["name"] or f"Life #{life['id']}"
        embed.add_field(
            name=f"{rank}. {title}: {life['score']} points",
            value=(
                (f"*“{life['epitaph']}”*\n" if life.get("epitaph") else "")
                + f"Lived to {life['age']} ({life['days']} days). "
                f"{life['cause']}.\n"
                + (f"🏆 {names}" if names else "No achievements")
            ),
            inline=False
        )

    # The best life's picture, if it had one.
    url, file = game.image_attachment(lives[0]["image"])
    send = {"embed": embed}

    if url:
        embed.set_thumbnail(url=url)

    if file:
        send["file"] = file

    await interaction.response.send_message(**send)


# -----------------------------------
# STORY HISTORY
# -----------------------------------

@bot.tree.command(
    name="story",
    description="Read the character's previous life events."
)
async def story(interaction: discord.Interaction):

    history = database.get_history()

    if not history:
        await interaction.response.send_message(
            "The story hasn't started yet!"
        )
        return

    embed = discord.Embed(
        title="📖 Life Story",
        color=discord.Color.purple()
    )

    for item in history:
        embed.add_field(
            name=f"Day {item['day']}: {item['event_title']}",
            value=(
                f"Decision: {item['chosen_option']}\n"
                f"Dice: {item['dice']}/20 — {item['outcome']}"
            ),
            inline=False
        )

    await interaction.response.send_message(embed=embed)


# -----------------------------------
# MANUAL DAY PROGRESSION
# -----------------------------------

@bot.tree.command(
    name="nextday",
    description="Force the current voting session to end."
)
@app_commands.checks.has_permissions(administrator=True)
async def nextday(interaction: discord.Interaction):

    state = database.get_game_state()

    if not state["active"]:
        await interaction.response.send_message(
            "There is no active voting session.",
            ephemeral=True
        )
        return

    await interaction.response.send_message(
        "Closing the poll and calculating the results!"
    )

    await game.finish_day(bot)


# -----------------------------------
# RESET GAME
# -----------------------------------

@bot.tree.command(
    name="reset",
    description="Reset the entire shared life."
)
@app_commands.checks.has_permissions(administrator=True)
async def reset(interaction: discord.Interaction):

    await interaction.response.send_message(
        "Resetting the game..."
    )

    database.update_game_state(epitaph=None, epitaph_message=None)
    engine.new_life(inherit=False)

    await interaction.followup.send(
        "The character has been reset. Use `/start` to begin again!"
    )


# -----------------------------------
# ERROR HANDLING
# -----------------------------------

@start.error
@nextday.error
@reset.error
@name.error
@pace.error
async def admin_error(interaction, error):

    if isinstance(error, app_commands.MissingPermissions):
        message = "You need administrator permissions to do that."
    else:
        message = "Something went wrong."

    if interaction.response.is_done():
        await interaction.followup.send(
            message,
            ephemeral=True
        )
    else:
        await interaction.response.send_message(
            message,
            ephemeral=True
        )


# -----------------------------------
# RUN
# -----------------------------------

async def main():

    if not TOKEN:
        raise RuntimeError(
            "DISCORD_TOKEN is missing from your .env file!"
        )

    database.initialize()

    async with bot:
        await bot.start(TOKEN)


import asyncio

if __name__ == "__main__":
    asyncio.run(main())