"""
Admin commands: /start, /name, /portrait, /pace, /shoplimit, /homelimit,
/activitylimit, /nextday, /reset.
"""

import discord
from discord import app_commands

import database
import engine
from engine import EMOJI

from ..client import bot
from ..cycle import finish_day, poll_lock, post_poll
from ..epitaph import pending_epitaph, settle_epitaph
from ..identity import (
    dress_embed,
    image_attachment,
    remove_portrait,
    set_life_identity,
    set_portrait,
)
from ..menus import MENU_MINUTES, MENU_TEXT, MENU_VISITS, visits_left
from ..schedule import PACES, crazy_hours_text, poll_hours
from ..text import legacy_text, personality_block


@bot.tree.command(name="start", description="Start the shared life simulator.")
@app_commands.describe(
    name="Optional: a name for this life",
    image="Optional: a picture or GIF for this life",
    image_url="Optional: a link to a picture or GIF instead",
)
@app_commands.default_permissions(administrator=True)
@app_commands.checks.has_permissions(administrator=True)
async def start(
    interaction: discord.Interaction,
    name: str | None = None,
    image: discord.Attachment | None = None,
    image_url: str | None = None,
):

    if database.get_game_state()["active"]:
        await interaction.response.send_message(
            "A voting session is already active!", ephemeral=True
        )
        return

    # Saving an uploaded picture can take a moment, and so can waiting
    # for the last results to finish posting.
    await interaction.response.defer()

    async with poll_lock():
        await begin(interaction, name, image, image_url)


async def begin(interaction, name, image, image_url):
    """/start's work, with the game's poll_lock() held."""

    # Another /start may have got there while this one waited.
    if database.get_game_state()["active"]:
        await interaction.followup.send("A voting session is already active!", ephemeral=True)
        return

    new = not database.get_character()["alive"]

    if new and pending_epitaph():
        await settle_epitaph(bot)

    legacy = engine.new_life() if new else None

    error = await set_life_identity(name, image, image_url)

    if error:
        await interaction.followup.send(f"{EMOJI.ERROR} {error}", ephemeral=True)

    character = database.get_character()
    life = engine.life_name(character)

    if new:
        message = (
            f"{EMOJI.NEW_LIFE} A new life begins: **{life}**! The community has a fresh "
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

    try:
        await post_poll(bot, interaction.channel)

    except discord.HTTPException:
        await interaction.followup.send(
            f"{EMOJI.ERROR} I couldn't post the poll here. Check that I can see this "
            "channel, send messages and embed links, then use `/start` again.",
            ephemeral=True,
        )


@bot.tree.command(
    name="pace", description="How many polls a day (each poll is one day of the life)."
)
@app_commands.describe(polls_per_day="1 to 3 polls a day")
@app_commands.choices(
    polls_per_day=[app_commands.Choice(name=f"{n} a day", value=n) for n in PACES]
)
@app_commands.default_permissions(administrator=True)
@app_commands.checks.has_permissions(administrator=True)
async def pace(interaction: discord.Interaction, polls_per_day: app_commands.Choice[int]):

    database.update_game_state(pace=polls_per_day.value)

    hours = ", ".join(f"{h:02d}:00" for h in poll_hours(polls_per_day.value))

    await interaction.response.send_message(
        f"{EMOJI.PACE} Now **{polls_per_day.value} poll(s) a day**, changing over at "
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
@app_commands.default_permissions(administrator=True)
@app_commands.checks.has_permissions(administrator=True)
async def shoplimit(interaction: discord.Interaction, visits_per_day: app_commands.Choice[int]):

    database.update_game_state(shop_limit=visits_per_day.value)
    await interaction.response.send_message(menu_limit_message("shop", visits_per_day.value))


@bot.tree.command(
    name="homelimit", description="How many times a day players can go house hunting with /home."
)
@app_commands.describe(visits_per_day="0 turns house hunting off")
@app_commands.choices(visits_per_day=VISIT_CHOICES)
@app_commands.default_permissions(administrator=True)
@app_commands.checks.has_permissions(administrator=True)
async def homelimit(interaction: discord.Interaction, visits_per_day: app_commands.Choice[int]):

    database.update_game_state(home_limit=visits_per_day.value)
    await interaction.response.send_message(menu_limit_message("home", visits_per_day.value))


@bot.tree.command(
    name="activitylimit", description="How many times a day players can use /activity."
)
@app_commands.describe(visits_per_day="0 turns activities off")
@app_commands.choices(visits_per_day=VISIT_CHOICES)
@app_commands.default_permissions(administrator=True)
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
@app_commands.default_permissions(administrator=True)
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
        await interaction.followup.send(f"{EMOJI.ERROR} {error}", ephemeral=True)
        return

    character = database.get_character()
    embed = discord.Embed(
        title=f"{EMOJI.MEET} Meet {engine.life_name(character)}",
        description="This life has a new name and look.",
        color=discord.Color.teal(),
    )

    await interaction.followup.send(**dress_embed(embed, character, large=True))


def portrait_label(portrait):
    """How the admin sees a character in the list: "😈 Pib, the mischievous demon"."""

    info = engine.PORTRAITS[portrait]

    if "name" in info:
        return f"{info['emoji']} {info['name']}, {info['title']}"

    return f"{info['emoji']} {info['title'][0].upper()}{info['title'][1:]}"


async def portrait_choices(interaction: discord.Interaction, current: str):
    """The characters matching what the admin has typed so far (25 at most)."""

    typed = current.lower()
    return [
        app_commands.Choice(name=portrait_label(portrait), value=portrait)
        for portrait in engine.PORTRAITS
        if typed in portrait_label(portrait).lower() or typed in portrait
    ][:25]


@bot.tree.command(
    name="portrait",
    description="Give a game character (Pib, the rival, the partner...) a picture for their events.",
)
@app_commands.describe(
    character="Who the picture is of",
    image="A picture or GIF of them",
    image_url="A link to a picture or GIF instead of uploading one",
    remove="Take their picture away",
)
@app_commands.autocomplete(character=portrait_choices)
@app_commands.default_permissions(administrator=True)
@app_commands.checks.has_permissions(administrator=True)
async def portrait(
    interaction: discord.Interaction,
    character: str,
    image: discord.Attachment | None = None,
    image_url: str | None = None,
    remove: bool = False,
):

    if character not in engine.PORTRAITS:
        await interaction.response.send_message("Pick a character from the list.", ephemeral=True)
        return

    label = portrait_label(character)

    if remove:
        remove_portrait(character)
        await interaction.response.send_message(
            f"{EMOJI.PORTRAIT} {label} no longer has a picture."
        )
        return

    if image is None and not image_url:
        # Nothing to change: show the picture they have now.
        url, file = image_attachment(database.get_pictures().get(character), "portrait")

        if not url:
            await interaction.response.send_message(
                f"{label} has no picture yet. Add one with `image` or `image_url`.",
                ephemeral=True,
            )
            return

        embed = discord.Embed(title=label, color=discord.Color.teal())
        embed.set_image(url=url)
        send = {"embed": embed, "ephemeral": True}

        if file:
            send["file"] = file

        await interaction.response.send_message(**send)
        return

    # Saving an uploaded picture can take a moment.
    await interaction.response.defer()
    error = await set_portrait(character, image, image_url)

    if error:
        await interaction.followup.send(f"{EMOJI.ERROR} {error}", ephemeral=True)
        return

    url, file = image_attachment(database.get_pictures()[character], "portrait")
    embed = discord.Embed(
        title=f"{EMOJI.PORTRAIT} {label}",
        description="Their picture now shows on polls they're in, and in `/gallery`.",
        color=discord.Color.teal(),
    )

    if url:
        embed.set_image(url=url)

    send = {"embed": embed}

    if file:
        send["file"] = file

    await interaction.followup.send(**send)


@bot.tree.command(name="nextday", description="Force the current voting session to end.")
@app_commands.default_permissions(administrator=True)
@app_commands.checks.has_permissions(administrator=True)
async def nextday(interaction: discord.Interaction):

    state = database.get_game_state()

    if not state["active"]:
        await interaction.response.send_message(
            "There is no active voting session.", ephemeral=True
        )
        return

    if poll_lock().locked():
        await interaction.response.send_message(
            "The poll is still being posted or closed. Try again in a moment.", ephemeral=True
        )
        return

    await interaction.response.send_message("Closing the poll and calculating the results!")

    await finish_day(bot)


@bot.tree.command(name="reset", description="Reset the entire shared life.")
@app_commands.default_permissions(administrator=True)
@app_commands.checks.has_permissions(administrator=True)
async def reset(interaction: discord.Interaction):

    await interaction.response.send_message("Resetting the game...")

    async with poll_lock():
        database.update_game_state(epitaph=None, epitaph_message=None)
        engine.new_life(inherit=False)

    await interaction.followup.send("The character has been reset. Use `/start` to begin again!")


@start.error
@nextday.error
@reset.error
@name.error
@portrait.error
@pace.error
@shoplimit.error
@homelimit.error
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
