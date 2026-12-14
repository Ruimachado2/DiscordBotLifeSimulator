"""
/token: spend your own personal tokens (engine/tokens.py). Every spend
is posted in the game's channel with your name, and changes how the
character feels about you.
"""

import discord
from discord import app_commands

import database
import engine

from ..channel import find_channel
from ..client import bot

token_group = app_commands.Group(name="token", description="Your own personal tokens.")


def spell_choices(spells):
    return [
        app_commands.Choice(name=f"{spell['emoji']} {spell['name']}"[:100], value=flag)
        for flag, spell in spells.items()
    ]


async def announce(interaction, text):
    """Post a token action in the game's channel (or here, if it can't be found)."""

    channel = await find_channel(bot, database.get_game_state()["channel_id"])

    if channel is None or channel.id == interaction.channel_id:
        await interaction.response.send_message(text)
        return

    await channel.send(text)
    await interaction.response.send_message(
        "Done: it's posted in the game's channel.", ephemeral=True
    )


async def cast(interaction, spell):
    """Cast a blessing or a curse and say so in public."""

    database.remember_player_name(interaction.user.id, interaction.user.name)
    problem = engine.cast_spell(spell, interaction.user.id)

    if problem:
        await interaction.response.send_message(f"🪙 {problem}", ephemeral=True)
        return

    details = engine.SPELLS[spell]
    character = database.get_character()
    player = engine.player(interaction.user.id)
    cursed = spell in engine.CURSES
    verb = "cursed" if cursed else "blessed"
    name = engine.life_name(character)
    lines = [
        f"{details['emoji']} **{interaction.user.display_name}** {verb} {name} with "
        f"**{details['name']}**: {details['description'].lower()}. "
        f"It lasts {details['days']} day(s).",
        f"💗 {name} now feels: {engine.favour_word(player['favour'])} "
        f"about {interaction.user.display_name}.",
    ]

    if cursed:
        lines.append(
            f"A natural {engine.CURSE_BREAKS_ON} will break it and send it back at the caster."
        )

    await announce(interaction, "\n".join(lines))


@token_group.command(
    name="status", description="Your tokens and how the character feels about you."
)
async def token_status(interaction: discord.Interaction):
    text = engine.player_text(interaction.user.id, database.get_character())
    await interaction.response.send_message(text, ephemeral=True)


@token_group.command(name="bless", description="Spend a token on a blessing for a few days.")
@app_commands.describe(blessing="Which blessing")
@app_commands.choices(blessing=spell_choices(engine.BLESSINGS))
async def token_bless(interaction: discord.Interaction, blessing: app_commands.Choice[str]):
    await cast(interaction, blessing.value)


@token_group.command(
    name="curse", description="Spend a token on a curse. The character won't like you for it."
)
@app_commands.describe(curse="Which curse")
@app_commands.choices(curse=spell_choices(engine.CURSES))
async def token_curse(interaction: discord.Interaction, curse: app_commands.Choice[str]):
    await cast(interaction, curse.value)


@token_group.command(
    name="loud", description="Spend a token: your vote counts double in today's poll."
)
async def token_loud(interaction: discord.Interaction):
    database.remember_player_name(interaction.user.id, interaction.user.name)
    problem = engine.use_loud_voice(interaction.user.id)

    if problem:
        await interaction.response.send_message(f"🪙 {problem}", ephemeral=True)
        return

    await announce(
        interaction,
        f"📣 **{interaction.user.display_name}** is using their loud voice: their vote counts "
        f"{engine.LOUD_WEIGHT} times in today's poll. If what they shout for goes wrong, "
        "they'll get the blame.",
    )


bot.tree.add_command(token_group)
