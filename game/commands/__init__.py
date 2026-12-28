"""
The slash commands. Importing this package registers them on the bot.

    admin.py   /start, /name, /portrait, /pace, /shoplimit,
               /activitylimit, /nextday, /reset (administrators)
    info.py    /status, /voters, /hall, /story, /recap, /gallery, /casefile
               (everyone)
    menus.py   /shop, /activity (everyone)
    predict.py /predict: guess how the open poll's roll will go (everyone)
    tokens.py  /token status, bless, curse, loud, sponsor, name, exorcise,
               donate, hex: personal tokens (everyone)
"""

from . import admin, info, menus, predict, tokens
