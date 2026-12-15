"""
The weekly recap post (and /recap): how the stats moved, the best and
worst moments, achievements and the most active voters.
"""

import discord

import database
import engine
from engine import EMOJI

from .channel import find_channel
from .identity import dress_embed
from .text import STAT_LABELS


def moment_text(row):
    return (
        f"Day {row['day']}: **{row['event_title']}**, "
        f"{row['outcome'].lower()} ({row['chosen_option']})"
    )


def recap_embed(data, character, title=f"{EMOJI.RECAP} Weekly recap"):
    """The recap as an embed (data from engine.recap)."""

    life = engine.life_name(character)
    days = (
        f"Day {data['first_day']}"
        if data["first_day"] == data["last_day"]
        else f"Days {data['first_day']}–{data['last_day']}"
    )

    embed = discord.Embed(
        title=f"{title}: {life}",
        description=(
            f"{days}: {data['decisions']} decisions, {data['successes']} of them went well."
        ),
        color=discord.Color.teal(),
    )

    embed.add_field(
        name=f"{EMOJI.RECAP_STATS} How the stats moved",
        value="\n".join(
            f"{STAT_LABELS[stat]} {first} → **{last}** `{spark}`"
            for stat, (first, last, spark) in data["stats"].items()
        ),
        inline=False,
    )

    if data["best"]:
        embed.add_field(
            name=f"{EMOJI.BEST_MOMENT} Best moment", value=moment_text(data["best"]), inline=False
        )

    if data["worst"]:
        embed.add_field(
            name=f"{EMOJI.WORST_MOMENT} Worst moment",
            value=moment_text(data["worst"]),
            inline=False,
        )

    if data["achievements"]:
        embed.add_field(
            name=f"{EMOJI.ACHIEVEMENT} Achievements",
            value=", ".join(data["achievements"]),
            inline=False,
        )

    if data["voters"]:
        embed.add_field(
            name=f"{EMOJI.VOTERS} Most active voters",
            value="\n".join(
                f"{EMOJI.MEDALS[i]} **{name}**: {days} day{'s' if days != 1 else ''}"
                for i, (name, days) in enumerate(data["voters"])
            ),
            inline=False,
        )

    footer = f"{EMOJI.PERSONALITY} {engine.personality_text(character)}"
    momentum = engine.momentum_text(character)

    if momentum:
        footer += f"  •  {momentum}"

    embed.set_footer(text=footer)

    return embed


def current_recap():
    """The recap since the last weekly post (None if nothing happened)."""

    return engine.recap(database.get_game_state()["recap_day"] or 0)


async def post_weekly_recap(bot):
    """Post the week's recap in the game channel and start a new week."""

    state = database.get_game_state()
    character = database.get_character()
    data = engine.recap(state["recap_day"] or 0)

    if not data or not character["alive"]:
        return False

    channel = await find_channel(bot, state["channel_id"])

    if channel is None:
        return False

    await channel.send(**dress_embed(recap_embed(data, character), character))
    database.update_game_state(recap_day=data["last_day"])

    return True
