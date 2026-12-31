"""
/token: spend your own personal tokens (engine/tokens.py). Every spend
is posted in the game's channel with your name, and changes how the
character feels about you.
"""

import discord
from discord import app_commands

import database
import engine
from engine import EMOJI
from events import EVENTS

from ..channel import find_channel
from ..client import bot
from ..text import player_name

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
        await interaction.response.send_message(f"{EMOJI.PERSONAL_TOKEN} {problem}", ephemeral=True)
        return

    details = engine.SPELLS[spell]
    character = database.get_character()
    player = engine.player(interaction.user.id)
    cursed = spell in engine.CURSES
    verb = "cursed" if cursed else "blessed"
    name = engine.life_name(character)
    lines = [
        f"{details['emoji']} **{player_name(interaction.user)}** {verb} {name} with "
        f"**{details['name']}**: {details['description'].lower()}. "
        f"It lasts {details['days']} day(s).",
        f"{EMOJI.FAVOUR} {name} now feels: {engine.favour_word(player['favour'])} "
        f"about {player_name(interaction.user)}.",
    ]

    if cursed:
        lines.append(
            f"A natural {engine.ROLL_TO_BREAK_CURSES} will break it and send it back at the caster."
        )

    await announce(interaction, "\n".join(lines))


@token_group.command(
    name="status", description="Your tokens and how the character feels about you."
)
async def token_status(interaction: discord.Interaction):
    character = database.get_character()
    text = engine.player_text(interaction.user.id, character)
    revenge = engine.revenge_text(interaction.user.id, character["day"])

    if revenge:
        text += "\n" + revenge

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
        await interaction.response.send_message(f"{EMOJI.PERSONAL_TOKEN} {problem}", ephemeral=True)
        return

    await announce(
        interaction,
        f"{EMOJI.LOUD_VOICE} **{player_name(interaction.user)}** is using their loud voice: their vote counts "
        f"{engine.LOUD_VOTE_WEIGHT} times in today's poll. If what they shout for goes wrong, "
        "they'll get the blame.",
    )


@token_group.command(
    name="sponsor", description="Spend a token: an option of today's poll gets +1 if it wins."
)
@app_commands.describe(option="The option's letter (A, B, C...)")
async def token_sponsor(interaction: discord.Interaction, option: str):
    state = database.get_game_state()
    event = next((e for e in EVENTS if e["id"] == state["current_event"]), None)

    if not state["active"] or event is None:
        await interaction.response.send_message(
            f"{EMOJI.PERSONAL_TOKEN} There's no poll open to sponsor.", ephemeral=True
        )
        return

    letter = option.strip().upper()[:1]
    index = ord(letter) - ord("A") if letter.isalpha() else -1
    character = database.get_character()
    event = engine.personalise_event(event, character)

    database.remember_player_name(interaction.user.id, interaction.user.name)
    problem = engine.sponsor_option(interaction.user.id, event, index)

    if problem:
        await interaction.response.send_message(f"{EMOJI.PERSONAL_TOKEN} {problem}", ephemeral=True)
        return

    await announce(
        interaction,
        f"{EMOJI.SPONSOR} **{player_name(interaction.user)}** is sponsoring option **{letter}**: if it wins, "
        f"its roll gets +{engine.SPONSOR_BONUS}. If it works the character will be grateful; "
        "if it goes wrong, they'll remember who backed it.",
    )


@token_group.command(name="name", description="Spend a token: name the next partner, baby or pet.")
@app_commands.describe(who="Who gets the name", name="The name")
@app_commands.choices(
    who=[
        app_commands.Choice(name=f"The next {word}", value=key)
        for key, word in engine.NAMEABLE.items()
    ]
)
async def token_name(interaction: discord.Interaction, who: app_commands.Choice[str], name: str):
    database.remember_player_name(interaction.user.id, interaction.user.name)
    problem = engine.reserve_name(interaction.user.id, who.value, name)

    if problem:
        await interaction.response.send_message(f"{EMOJI.PERSONAL_TOKEN} {problem}", ephemeral=True)
        return

    picked = engine.pending_names()[who.value][0]
    await announce(
        interaction,
        f"{EMOJI.NAME_PICKED} **{player_name(interaction.user)}** has picked a name: the next "
        f"{engine.NAMEABLE[who.value]} will be called **{picked}**.",
    )


@token_group.command(
    name="exorcise",
    description="Spend a token: you can't be possessed today, and the newest curse is lifted.",
)
async def token_exorcise(interaction: discord.Interaction):
    database.remember_player_name(interaction.user.id, interaction.user.name)
    problem, lifted = engine.exorcise(interaction.user.id)

    if problem:
        await interaction.response.send_message(f"{EMOJI.PERSONAL_TOKEN} {problem}", ephemeral=True)
        return

    who = player_name(interaction.user)
    text = f"{EMOJI.EXORCISE} **{who}** lit a candle and said the words: no spirit can possess them today."

    if lifted:
        text += f"\nIt also lifted **{lifted}**. The character is grateful."

    await announce(interaction, text)


@token_group.command(
    name="donate",
    description=f"Give {engine.PERSONAL_TOKENS_TO_GET_COMMUNITY_TOKEN} of your tokens to the community as one community token.",
)
async def token_donate(interaction: discord.Interaction):
    database.remember_player_name(interaction.user.id, interaction.user.name)
    problem = engine.donate(interaction.user.id)

    if problem:
        await interaction.response.send_message(f"{EMOJI.PERSONAL_TOKEN} {problem}", ephemeral=True)
        return

    tokens = database.get_character()["tokens"]
    await announce(
        interaction,
        f"{EMOJI.DONATE} **{player_name(interaction.user)}** gave {engine.PERSONAL_TOKENS_TO_GET_COMMUNITY_TOKEN} of their own tokens "
        f"to the community: it now has {tokens} community token(s) to veto an event or "
        "reroll a failure, by vote. The character is touched.",
    )


@token_group.command(
    name="hex", description="Spend a token on another voter: possess, mute, swap votes or steal."
)
@app_commands.describe(
    voter="Who to hex", hex="What to do to them (possess, mute and swap land when the poll closes)"
)
@app_commands.choices(
    hex=[
        app_commands.Choice(name=f"{emoji} {title}: {text}"[:100], value=kind)
        for kind, (emoji, title, text) in engine.HEXES.items()
    ]
)
async def token_hex(
    interaction: discord.Interaction, voter: discord.Member, hex: app_commands.Choice[str]
):
    if voter.bot:
        await interaction.response.send_message(
            f"{EMOJI.PERSONAL_TOKEN} Bots are immune to hexes.", ephemeral=True
        )
        return

    database.remember_player_name(interaction.user.id, interaction.user.name)
    database.remember_player_name(voter.id, voter.name)
    problem, line = engine.hex_player(interaction.user.id, voter.id, hex.value)

    if problem:
        await interaction.response.send_message(f"{EMOJI.PERSONAL_TOKEN} {problem}", ephemeral=True)
        return

    await announce(interaction, f"{line}\n<@{voter.id}>, you can hex them back for free.")


bot.tree.add_command(token_group)
