"""
The slash commands. Importing this package registers them on the bot.

    admin.py   /start, /name, /pace, /shoplimit, /nextday, /reset
               (administrators)
    info.py    /status, /voters, /hall, /story, /recap (everyone)
    shop.py    /shop (everyone)
"""

from . import admin, info, shop
