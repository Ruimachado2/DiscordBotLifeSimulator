"""
/shop, /home and /activity: anyone can start a menu vote, a few times a day
(see game.menus).
"""

import discord

import database

from ..client import bot, schedule_menu_close
from ..menus import MENU_TEXT, open_menu


async def start_menu(interaction, kind):
    await interaction.response.defer(ephemeral=True)

    problem, ends_at = await open_menu(bot, kind, interaction.user)
    emoji = MENU_TEXT[kind]["emoji"]

    if problem:
        await interaction.followup.send(f"{emoji} {problem}", ephemeral=True)
        return

    schedule_menu_close(database.current_game(), kind, ends_at)

    await interaction.followup.send(
        f"{emoji} The vote is open in the game's channel!", ephemeral=True
    )


@bot.tree.command(name="shop", description="Open the shop: everyone votes on one thing to buy.")
async def shop(interaction: discord.Interaction):
    await start_menu(interaction, "shop")


@bot.tree.command(name="home", description="House hunting: everyone votes on moving.")
async def home(interaction: discord.Interaction):
    await start_menu(interaction, "home")


@bot.tree.command(
    name="activity",
    description="Do something with the day: the gym, a job hunt, a course, a night out...",
)
async def activity(interaction: discord.Interaction):
    await start_menu(interaction, "activity")
