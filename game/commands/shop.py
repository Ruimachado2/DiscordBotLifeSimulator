"""
/shop: anyone can open the shop, a few times a day (see game.shop).
"""

import discord

from ..client import bot, schedule_shop_close
from ..shop import open_shop


@bot.tree.command(name="shop", description="Open the shop: everyone votes on one thing to buy.")
async def shop(interaction: discord.Interaction):

    await interaction.response.defer(ephemeral=True)

    problem, ends_at = await open_shop(bot, interaction.user)

    if problem:
        await interaction.followup.send(f"🛒 {problem}", ephemeral=True)
        return

    schedule_shop_close(ends_at)

    await interaction.followup.send(
        "🛒 The shop is open! The vote is in the game's channel.", ephemeral=True
    )
