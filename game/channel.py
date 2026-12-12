"""
Finding the game's channel (the one the poll is posted in).
"""

import discord


async def find_channel(bot, channel_id):
    if not channel_id:
        return None

    channel = bot.get_channel(channel_id)

    if channel is None:
        try:
            channel = await bot.fetch_channel(channel_id)
        except discord.HTTPException:
            return None

    return channel
