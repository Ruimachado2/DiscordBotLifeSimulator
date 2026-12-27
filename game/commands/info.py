"""
Commands anyone can use: /status, /achievements, /voters, /hall, /deaths,
/story, /recap, /gallery, /casefile.
"""

from datetime import datetime
from typing import Any

import discord

import database
import engine
from engine import EMOJI

from ..client import bot
from ..identity import dress_embed, image_attachment
from ..menus import MENU_KINDS, MENU_TEXT, menu_limit, visits_left
from ..recap import current_recap, recap_embed
from ..schedule import crazy_on, current_pace
from ..text import status_text


@bot.tree.command(name="status", description="Check the character's current statistics.")
async def status(interaction: discord.Interaction):

    character = database.get_character()

    embed = discord.Embed(
        title=f"{EMOJI.CHARACTER_STATUS} Character Status", color=discord.Color.blue()
    )

    embed.description = (
        f"**Age:** {character['age']} years old "
        f"({engine.stage_name(character['age'])})\n"
        f"**Day:** {character['day']}"
    )

    if not character["alive"]:
        embed.description += (
            f"\n\n{EMOJI.GRAVE} **Deceased:** {character['cause_of_death']}. "
            "An admin can use /start to begin a new life."
        )

    embed.add_field(name="Statistics", value=status_text(character), inline=False)

    unlocked = [
        engine.ACHIEVEMENTS_BY_ID[a]
        for a in database.get_unlocked()
        if a in engine.ACHIEVEMENTS_BY_ID
    ]

    embed.add_field(
        name=f"{EMOJI.ACHIEVEMENT} Achievements ({len(unlocked)} of {len(engine.ACHIEVEMENTS)})",
        value=", ".join(a["name"] for a in unlocked) or "None yet",
        inline=False,
    )

    footer = []

    if character["vote_streak"]:
        footer.append(f"Turnout streak: {character['vote_streak']} day(s)")

    state = database.get_game_state()
    footer.append(f"{current_pace(state)} poll(s) a day")

    for kind in MENU_KINDS:
        if menu_limit(state, kind):
            footer.append(
                f"{MENU_TEXT[kind]['command']} left today: "
                f"{visits_left(state, kind)} of {menu_limit(state, kind)}"
            )

    crazy = crazy_on(datetime.now().astimezone().date(), state)

    if crazy:
        footer.append(f"{crazy['emoji']} Crazy Day: {crazy['name']}")
    embed.set_footer(text=" • ".join(footer))

    await interaction.response.send_message(**dress_embed(embed, character))


@bot.tree.command(
    name="voters", description="Who has been shaping this life: the voter leaderboard."
)
async def voters(interaction: discord.Interaction):

    stats = sorted(
        database.get_voter_stats(), key=lambda row: (-row["backed_winner"], -row["days"])
    )

    if not stats:
        await interaction.response.send_message("Nobody has voted in this life yet!")
        return

    character = database.get_character()
    embed = discord.Embed(
        title=f"{EMOJI.VOTERS} Voters in the life of {engine.life_name(character)}",
        description="\n".join(
            f"**{row['name'] or 'Someone'}**: {row['days']} days voted, "
            f"{row['backed_winner']} winning picks"
            + (f", {row['deadly']} deadly" if row["deadly"] else "")
            + (f", {row['lucky']} {EMOJI.VOTER_LUCKY}" if row["lucky"] else "")
            + (f", {row['jinxed']} {EMOJI.VOTER_JINXED}" if row["jinxed"] else "")
            + f", {row['tokens']} {EMOJI.PERSONAL_TOKEN}, favour {row['favour']:+d}"
            for row in stats[:15]
        ),
        color=discord.Color.blue(),
    )

    awards = engine.voter_awards(stats)

    if awards:
        embed.add_field(
            name=f"{EMOJI.VOTER_AWARDS} Awards so far",
            value="\n".join(f"{title}: **{name}**" for title, name, _ in awards),
            inline=False,
        )

    await interaction.response.send_message(embed=embed)


@bot.tree.command(
    name="achievements", description="This life's achievements, and how close the next ones are."
)
async def achievements(interaction: discord.Interaction):

    character = database.get_character()
    unlocked = [
        engine.ACHIEVEMENTS_BY_ID[a]
        for a in database.get_unlocked()
        if a in engine.ACHIEVEMENTS_BY_ID
    ]
    locked = engine.achievement_progress(character)

    embed = discord.Embed(
        title=f"{EMOJI.ACHIEVEMENT} Achievements ({len(unlocked)} of {len(engine.ACHIEVEMENTS)})",
        color=discord.Color.gold(),
    )
    embed.add_field(
        name="Earned this life",
        value=(", ".join(a["name"] for a in unlocked) or "None yet")[:1024],
        inline=False,
    )
    embed.add_field(
        name="Closest",
        value="\n".join(achievement_line(a) for a in locked[:8]) or "Nothing left to earn!",
        inline=False,
    )

    hinted = [a for a in locked[8:] if a.get("hint")]

    if hinted:
        embed.add_field(
            name="Hints",
            value="\n".join(f"**{a['name']}**: {a['hint']}" for a in hinted[:6])[:1024],
            inline=False,
        )

    embed.set_footer(text=f"{len(locked)} still to earn")
    await interaction.response.send_message(embed=embed)


def achievement_line(achievement):
    """One locked achievement: what it needs, how far along, any hint."""

    line = f"**{achievement['name']}**: {achievement['description']}"

    if "goal" in achievement:
        line += f" ({max(0, achievement['now'])}/{achievement['goal']})"
    elif achievement.get("hint"):
        line += f". *{achievement['hint']}*"

    return line


@bot.tree.command(name="hall", description="The hall of past lives: the best scores so far.")
async def hall(interaction: discord.Interaction):

    lives = database.get_lives(order="score", limit=10)

    if not lives:
        await interaction.response.send_message("No life has ended yet. The hall is empty!")
        return

    embed = discord.Embed(
        title=f"{EMOJI.HALL_OF_LIVES} Hall of Past Lives", color=discord.Color.gold()
    )

    for rank, life in enumerate(lives, start=1):
        names = ", ".join(
            engine.ACHIEVEMENTS_BY_ID[a]["name"]
            for a in life["achievements"]
            if a in engine.ACHIEVEMENTS_BY_ID
        )
        title = life["name"] or f"Life #{life['id']}"
        embed.add_field(
            name=f"{rank}. {title}: {life['score']} points",
            value=(
                (f"*“{life['epitaph']}”*\n" if life.get("epitaph") else "")
                + f"Lived to {life['age']} ({life['days']} days). "
                f"{life['cause']}.\n"
                + (
                    f"{EMOJI.PERSONALITY} {life['personality']}\n"
                    if life.get("personality")
                    else ""
                )
                + (f"{EMOJI.ACHIEVEMENT} {names}" if names else "No achievements")
            ),
            inline=False,
        )

    # The best life's picture, if it had one.
    url, file = image_attachment(lives[0]["image"])
    send: dict[str, Any] = {"embed": embed}

    if url:
        embed.set_thumbnail(url=url)

    if file:
        send["file"] = file

    await interaction.response.send_message(**send)


@bot.tree.command(
    name="deaths", description="The death collection: every way a life here has ended."
)
async def deaths(interaction: discord.Interaction):

    collection = engine.death_collection()

    if not collection:
        await interaction.response.send_message(
            "No life has ended yet. The death collection is empty, for now."
        )
        return

    known, total, one_offs = engine.collection_count()
    lines = []

    for cause, found in collection.items():
        times = f" ×{found['times']}" if found["times"] > 1 else ""
        source = found["source"] or "a one-off disaster"
        lines.append(
            f"{EMOJI.DEATH_SEEN} **{cause}**{times}\n-# {source}, first in life #{found['first_life']}"
        )

    # Discord allows 4096 characters in a description: when there are
    # too many, the first found are left out.
    text = "\n".join(lines)

    while len(text) > 4000:
        lines.pop(0)
        text = "\n".join(lines)

    embed = discord.Embed(
        title=f"{EMOJI.GRAVE} The Death Collection",
        description=text,
        color=discord.Color.dark_grey(),
    )
    embed.set_footer(
        text=f"{known} of {total} ways to die found"
        + (f", plus {one_offs} one-off disaster(s)" if one_offs else "")
        + ". Losing is fun."
    )

    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="story", description="Read the character's previous life events.")
async def story(interaction: discord.Interaction):

    history = database.get_history()

    if not history:
        await interaction.response.send_message("The story hasn't started yet!")
        return

    embed = discord.Embed(title=f"{EMOJI.LIFE_STORY} Life Story", color=discord.Color.purple())
    turning_points = engine.turning_points_text()

    if turning_points:
        embed.description = (
            f"{EMOJI.TURNING_POINTS} **The choices that shaped this life so far**\n{turning_points}"
        )

    for item in history:
        embed.add_field(
            name=f"Day {item['day']}: {item['event_title']}",
            value=(
                f"Decision: {item['chosen_option']}\nDice: {item['dice']}/20 — {item['outcome']}"
            ),
            inline=False,
        )

    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="recap", description="How the life has gone since the last weekly recap.")
async def recap(interaction: discord.Interaction):

    character = database.get_character()
    data = current_recap()

    if not data:
        await interaction.response.send_message(
            "Nothing has happened since the last recap yet.", ephemeral=True
        )
        return

    embed = recap_embed(data, character, title=f"{EMOJI.RECAP} Recap so far")
    await interaction.response.send_message(**dress_embed(embed, character))


# A message holds 10 embeds: the list, and pictures of up to 9 characters.
GALLERY_PICTURES = 9


@bot.tree.command(name="casefile", description="The clues and suspects in the town mystery.")
async def casefile(interaction: discord.Interaction):

    character = database.get_character()
    # Once it's over, how it turned out.
    text = engine.mystery_text(character) or engine.mystery_ending(character)

    if not text:
        await interaction.response.send_message(
            "Nothing is puzzling the police at the moment. Give it time.", ephemeral=True
        )
        return

    embed = discord.Embed(
        title=f"{EMOJI.CASE_FILE} The case file", description=text, color=discord.Color.teal()
    )
    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="gallery", description="Everyone who has appeared in this life so far.")
async def gallery(interaction: discord.Interaction):

    character = database.get_character()
    seen = engine.gallery()

    if not seen:
        await interaction.response.send_message(
            "Nobody has turned up in this life yet. Give it a few days!", ephemeral=True
        )
        return

    lines = []

    for person in seen:
        times = "once" if person["times"] == 1 else f"{person['times']} times"
        lines.append(
            f"{person['emoji']} **{person['name']}**, {person['title']}: "
            f"since day {person['first_day']}, seen {times}"
        )

    embed = discord.Embed(
        title=f"{EMOJI.PORTRAIT} Gallery",
        description="\n".join(lines)[:4000],
        color=discord.Color.teal(),
    )
    send = dress_embed(embed, character)
    embeds = [embed]
    files = [send["file"]] if "file" in send else []
    pictures = database.get_pictures()
    shown = set()

    for person in seen:
        portrait = person["portrait"]

        if portrait not in pictures or portrait in shown:
            continue

        url, file = image_attachment(pictures[portrait], f"portrait_{portrait}")

        if not url:
            continue

        if len(embeds) > GALLERY_PICTURES:
            embed.set_footer(text="Some pictures didn't fit: the first ones met are shown.")
            break

        shown.add(portrait)
        picture = discord.Embed(
            title=f"{person['emoji']} {person['name']}", color=discord.Color.teal()
        )
        picture.set_image(url=url)
        embeds.append(picture)

        if file:
            files.append(file)

    await interaction.response.send_message(embeds=embeds, files=files)
