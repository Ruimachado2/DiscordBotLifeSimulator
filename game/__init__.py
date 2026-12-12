"""
The Discord side of the game: polls, buttons, embeds and slash
commands. The rules themselves are in engine/, the saved state in
database/. Every public name from the files below (except the commands)
is available as game.<name>.

    client.py      the bot object, the poll scheduler, restoring an open
                   poll after a restart
    cycle.py       the poll cycle: post a poll, finish it, veto, tick
    schedule.py    poll hours for each pace, the next change-over
    embeds.py      the poll, results and death messages
    text.py        text pieces shared by the embeds
    views.py       poll buttons and the lucky-token button
    epitaph.py     the epitaph vote after a death
    recap.py       the weekly recap post (and /recap)
    identity.py    a life's name and picture
    channel.py     finding the game's channel
    commands/      the slash commands (main.py loads them)
"""

from .schedule import *
from .channel import *
from .identity import *
from .text import *
from .embeds import *
from .views import *
from .epitaph import *
from .cycle import *
from .recap import *
