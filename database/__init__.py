"""
Everything the game saves, in SQLite. Use it as one module:
database.get_character(), database.save_vote()... Every public name from
the files below is available as database.<name>.

    connection.py  opening the database; use() picks another file
    schema.py      the tables, created when the bot starts
    character.py   the character's stats and fields
    state.py       the open poll, pace, shop and activities; resetting
                   the game
    votes.py       poll votes, lucky presses, voter credit
    menus.py       votes in the shop and activity votes
    history.py     what happened each day
    followups.py   follow-up events waiting for their day
    lives.py       finished lives, achievements, epitaph votes
    recap.py       daily stats and what the weekly recap reads
"""

from . import connection
from .character import *
from .connection import connect, use
from .followups import *
from .history import *
from .lives import *
from .menus import *
from .recap import *
from .schema import *
from .state import *
from .votes import *
