"""
One game per Discord server. Every slash command and button picks its
server's game before it runs (GameTree, GameView), so the code after
it can use database.* as if there were only one game. Scheduled jobs
pick each game themselves (see client.py).
"""

import discord
from discord import app_commands

import database


async def choose_game(interaction: discord.Interaction) -> bool:
    """
    Make the server's game the current one for this interaction (a new
    server gets a new game). Outside a server there is no game: say so
    and stop.
    """

    if interaction.guild_id is None:
        await interaction.response.send_message(
            "The life simulator only works in a server.", ephemeral=True
        )
        return False

    database.open_game(interaction.guild_id)
    database.select_game(interaction.guild_id)
    return True


class GameTree(app_commands.CommandTree):
    """The bot's slash commands, each run for the server's own game."""

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        return await choose_game(interaction)


class GameView(discord.ui.View):
    """Buttons that act on the game of the server they were pressed in."""

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        return await choose_game(interaction)
