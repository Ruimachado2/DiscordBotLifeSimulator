"""
Admin commands: /start, /name, /pace, /shoplimit, /activitylimit,
/nextday, /reset.
"""

import discord
from discord import app_commands

import database
import engine

from ..client import bot
from ..cycle import finish_day, start_day
from ..epitaph import pending_epitaph, settle_epitaph
from ..identity import dress_embed, set_life_identity
from ..menus import MENU_MINUTES, MENU_TEXT, MENU_VISITS, visits_left
from ..schedule import PACES, crazy_hours_text, poll_hours
from ..text import legacy_text, personality_block


@bot.tree.command(name="start", description="Start the shared life simulator.")
@app_commands.describe(
    name="Optional: a name for this life",
    image="Optional: a picture or GIF for this life",
    image_url="Optional: a link to a picture or GIF instead",
)
@app_commands.checks.has_permissions(administrator=True)
async def start(
    interaction: discord.Interaction,
    name: str | None = None,
    image: discord.Attachment | None = None,
    image_url: str | None = None,
):

    state = database.get_game_state()

    if state["active"]:
        await interaction.response.send_message(
            "A voting session is already active!", ephemeral=True
        )
        return

    new = not database.get_character()["alive"]

    # Saving an uploaded picture can take a moment.
    await interaction.response.defer()

    if new and pending_epitaph():
        await settle_epitaph(bot)

    legacy = engine.new_life() if new else None

    error = await set_life_identity(name, image, image_url)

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
            message += " " + legacy_text(legacy)

        message += (
            "\n\n**Personality** (it changes their odds and which "
            "events happen):\n" + personality_block(character)
        )

        if not character["life_name"]:
            message += "\nAn admin can give this life a name and picture with `/name`."
    else:
        message = f"Starting a new day in the life of **{life}**!"

    await interaction.followup.send(message)

    success = await start_day(bot, interaction.channel)

    if not success:
        return


@bot.tree.command(
    name="pace", description="How many polls a day (each poll is one day of the life)."
)
@app_commands.describe(polls_per_day="1 to 3 polls a day")
@app_commands.choices(
    polls_per_day=[app_commands.Choice(name=f"{n} a day", value=n) for n in PACES]
)
@app_commands.checks.has_permissions(administrator=True)
async def pace(interaction: discord.Interaction, polls_per_day: app_commands.Choice[int]):

    database.update_game_state(pace=polls_per_day.value)

    hours = ", ".join(f"{h:02d}:00" for h in poll_hours(polls_per_day.value))

    await interaction.response.send_message(
        f"⏱️ Now **{polls_per_day.value} poll(s) a day**, changing over at "
        f"{hours}. The open poll still closes at its own time. On a crazy day "
        f"there's also a new poll {crazy_hours_text()}."
    )


def menu_limit_message(kind, visits):
    text = MENU_TEXT[kind]

    if not visits:
        return (
            f"{text['emoji']} {text['command']} is now **turned off**. An open vote still finishes."
        )

    left = visits_left(database.get_game_state(), kind)
    return (
        f"{text['emoji']} Players can now use {text['command']} **{visits} time(s) a day** "
        f"({left} left today). Each vote lasts {MENU_MINUTES} minutes."
    )


VISIT_CHOICES = [
    app_commands.Choice(name="Off" if n == 0 else f"{n} a day", value=n) for n in MENU_VISITS
]


@bot.tree.command(
    name="shoplimit", description="How many times a day players can open the shop with /shop."
)
@app_commands.describe(visits_per_day="0 closes the shop")
@app_commands.choices(visits_per_day=VISIT_CHOICES)
@app_commands.checks.has_permissions(administrator=True)
async def shoplimit(interaction: discord.Interaction, visits_per_day: app_commands.Choice[int]):

    database.update_game_state(shop_limit=visits_per_day.value)
    await interaction.response.send_message(menu_limit_message("shop", visits_per_day.value))


@bot.tree.command(
    name="activitylimit", description="How many times a day players can use /activity."
)
@app_commands.describe(visits_per_day="0 turns activities off")
@app_commands.choices(visits_per_day=VISIT_CHOICES)
@app_commands.checks.has_permissions(administrator=True)
async def activitylimit(interaction: discord.Interaction, visits_per_day: app_commands.Choice[int]):

    database.update_game_state(activity_limit=visits_per_day.value)
    await interaction.response.send_message(menu_limit_message("activity", visits_per_day.value))


@bot.tree.command(name="name", description="Give the current life a name and a picture or GIF.")
@app_commands.describe(
    name="A name for this life",
    image="A picture or GIF for this life",
    image_url="A link to a picture or GIF instead of uploading one",
)
@app_commands.checks.has_permissions(administrator=True)
async def name(
    interaction: discord.Interaction,
    name: str | None = None,
    image: discord.Attachment | None = None,
    image_url: str | None = None,
):

    if name is None and image is None and not image_url:
        await interaction.response.send_message("Give a name, a picture, or both.", ephemeral=True)
        return

    await interaction.response.defer()
    error = await set_life_identity(name, image, image_url)

    if error:
        await interaction.followup.send(f"⚠️ {error}", ephemeral=True)
        return

    character = database.get_character()
    embed = discord.Embed(
        title=f"✨ Meet {engine.life_name(character)}",
        description="This life has a new name and look.",
        color=discord.Color.teal(),
    )

    await interaction.followup.send(**dress_embed(embed, character, large=True))


@bot.tree.command(name="nextday", description="Force the current voting session to end.")
@app_commands.checks.has_permissions(administrator=True)
async def nextday(interaction: discord.Interaction):

    state = database.get_game_state()

    if not state["active"]:
        await interaction.response.send_message(
            "There is no active voting session.", ephemeral=True
        )
        return

    await interaction.response.send_message("Closing the poll and calculating the results!")

    await finish_day(bot)


@bot.tree.command(name="reset", description="Reset the entire shared life.")
@app_commands.checks.has_permissions(administrator=True)
async def reset(interaction: discord.Interaction):

    await interaction.response.send_message("Resetting the game...")

    database.update_game_state(epitaph=None, epitaph_message=None)
    engine.new_life(inherit=False)

    await interaction.followup.send("The character has been reset. Use `/start` to begin again!")


@start.error
@nextday.error
@reset.error
@name.error
@pace.error
@shoplimit.error
@activitylimit.error
async def admin_error(interaction, error):

    if isinstance(error, app_commands.MissingPermissions):
        message = "You need administrator permissions to do that."
    else:
        message = "Something went wrong."

    if interaction.response.is_done():
        await interaction.followup.send(message, ephemeral=True)
    else:
        await interaction.response.send_message(message, ephemeral=True)
