"""
The Discord side of the game: polls, buttons, embeds and slash
commands. The rules themselves are in engine/, the saved state in
database/. Every public name from the files below (except the commands)
is available as game.<name>.

    client.py      the bot object, the poll scheduler, restoring an open
                   poll or menu vote after a restart
    cycle.py       the poll cycle: post a poll, finish it, veto, tick
    schedule.py    poll hours for each pace and crazy days, the next
                   change-over
    embeds.py      the poll, results and death messages
    text.py        text pieces shared by the embeds
    views.py       poll buttons and the lucky-token button
    menus.py       /shop and /activity votes: visits a day, buttons, results
    epitaph.py     the epitaph vote after a death
    recap.py       the weekly recap post (and /recap)
    identity.py    a life's name and picture, and characters' portraits
    channel.py     finding the game's channel
    games.py       one game per server: commands and buttons pick theirs
    commands/      the slash commands (main.py loads them)
"""

from .channel import *
from .cycle import *
from .embeds import *
from .epitaph import *
from .games import *
from .identity import *
from .menus import *
from .recap import *
from .schedule import *
from .text import *
from .views import *
