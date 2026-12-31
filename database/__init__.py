"""
Everything the game saves, in SQLite. Use it as one module:
database.get_character(), database.save_vote()... Every public name from
the files below is available as database.<name>.

One database holds many games (one per Discord server). Every function
works on the current game, chosen with `with database.game(game_id):`
(or select_game() once, in the playtester); open_game() makes a new
one. Calling a function before choosing a game fails loudly.

    connection.py  the shared connection; use() picks another file;
                   game() chooses the game
    schema.py      the tables, created when the bot starts
    character.py   the character's stats and fields
    ambitions.py   the steps done of each life ambition
    conduct.py     how honest and how kind the choices have been
    marks.py       resting points of stats moved by choices
    mishaps.py     the freak death that was narrowly missed
    cast.py        the recurring cast: rival, neighbour, mentor, ex, witch
    state.py       the open poll, pace, shop and activities; resetting
                   the game; opening and listing games
    votes.py       poll votes, lucky presses, voter credit
    players.py     players' personal tokens, favour and token actions
    menus.py       votes in the shop, activity and home votes
    history.py     what happened each day
    home.py        the savings goal and the parents' patience
    consequences.py  which choice brought what about
    followups.py   follow-up events waiting for their day
    moments.py     /predict guesses and the last high-stakes poll
    moodlets.py    when each of the character's moods wears off
    experiences.py life experiences (learning to drive...) and their day
    demon.py       when life last changed, for the mischievous demon
    henchperson.py the henchperson's name and loyalty
    disasters.py   how far each spreading disaster has spread
    investments.py what the money put into each pot is worth
    lives.py       finished lives, achievements, epitaph votes
    recap.py       daily stats and what the weekly recap reads
    reputation.py  the character's standing with each faction
    portraits.py   characters' pictures, and who appeared in this life
    wishes.py      the character's wants and fears
    thoughts.py    how long each thought is dwelt on
    town_ties.py   how the townsfolk stand with each other
    witch.py       who the witch's stolen powers were aimed at
"""

from . import connection
from .ambitions import *
from .cast import *
from .character import *
from .conduct import *
from .connection import (
    as_it_is,
    close,
    connect,
    current_game,
    game,
    remembered,
    select_game,
    use,
)
from .consequences import *
from .demon import *
from .disasters import *
from .experiences import *
from .followups import *
from .henchperson import *
from .history import *
from .home import *
from .investments import *
from .lives import *
from .marks import *
from .menus import *
from .mishaps import *
from .moments import *
from .moodlets import *
from .players import *
from .portraits import *
from .recap import *
from .reputation import *
from .schema import *
from .state import *
from .thoughts import *
from .town_ties import *
from .votes import *
from .wishes import *
from .witch import *
