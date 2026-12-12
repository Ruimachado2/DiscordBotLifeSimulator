"""
Starts the Discord bot: python main.py

The bot's token is read from the .env file (DISCORD_TOKEN). Where the
code is:

    game/       the Discord side: polls, buttons, embeds, commands
    engine/     the game rules, and engine/data/ the numbers to tune
    database/   everything saved, in SQLite
    events/     the event cards
    playtest.py the offline tester (playtester/ holds its code)
"""

import asyncio
import os

from dotenv import load_dotenv

import database
import game.commands  # registers the slash commands
from game.client import bot


load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")


async def main():

    if not TOKEN:
        raise RuntimeError(
            "DISCORD_TOKEN is missing from your .env file!"
        )

    database.initialize()

    async with bot:
        await bot.start(TOKEN)


if __name__ == "__main__":
    asyncio.run(main())
