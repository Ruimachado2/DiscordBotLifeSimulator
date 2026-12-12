"""
The slash commands. Importing this package registers them on the bot.

    admin.py   /start, /name, /pace, /nextday, /reset (administrators)
    info.py    /status, /voters, /hall, /story, /recap (everyone)
"""

from . import admin, info
