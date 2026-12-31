"""
The game rules, with no Discord code.

Both the Discord bot (bot/) and the offline tester (playtester/) use the
engine, so testing offline exercises exactly the same logic the players
get. Use it as one module: engine.play_day(), engine.STATS... Every
public name from the files below is available as engine.<name>.

Where things are:

    data/          numbers and lists to edit (see data/__init__.py)

    day.py         play_day(): one whole day, using everything below
    event_draw.py  choosing the day's event
    options.py     conditions, and the options a poll offers
    doors.py       the shut door: one option the poll shows greyed out
    modifiers.py   roll modifiers and success chances
    rolls.py       votes, the dice, outcome levels and their texts
    effects.py     card effects, "sets", flags and traits
    daily.py       daily costs, stat drift, health, old age, death
    injuries.py    lasting injuries from failures that hurt, and healing
    items.py       taking the least valuable item away ("-item_any")
    phoenix_amulet.py
                   the Phoenix Amulet: cheating death once, and coming back wrong
    disasters.py   fires, floods, snails, rumours and car or house trouble
                   that get worse every night
    investments.py money put into pots that change value every night
    depression.py  gloom building up from low days, and depression
    stages.py      life stages and forms
    names.py       names of the people and pets in card text
    mutations.py   mutations: stacking traits with their own poll options
    cast.py        the recurring cast: a rival, a neighbour, a mentor, an ex, the bunny man
    portraits.py   which characters a card features (for their pictures),
                   and who has appeared in this life (/gallery)
    personality.py a life's random personality and what it changes
    growth.py      momentum, and the personality growing from choices
    henchperson.py hired help who takes the fall for failures
    partner.py     the partner's personality and compatibility; lovers,
                   affairs and the juggling penalty
    crossovers.py  systems meeting: two states together change rolls and
                   draws, and big changes bring reactions the next day
    factions.py    standing with the factions, changed by card outcomes
    hedge_war.py     the bin war: weapons in battle, the war record at the summit
    song_contest.py  the song contest's juries: points by faction standing
    places.py      home, and the places cards send the character to:
                   abroad (Flumpania) or where time stands still
    menus.py       the shop, activities and homes: votes players start themselves
    home.py        saving up, and the parents losing patience
    meltdowns.py   stress meltdowns and the spiral that follows
    wanted.py      hunters after a wronged character, and their ambushes
    conditional_stats.py  stats that only apply at school or with a job
    witch.py       the witch's stolen powers: an extra frog option on polls
    demon.py       the mischievous demon who moves in when life is in a rut
    moodlets.py    moods that wear off after a few days, and fuse
    experiences.py life experiences: a record of things that happened
                   (learning to drive...) that cards can check
    echoes.py      cards that bring up a real past day by name
    conduct.py     what the character is known for (honest, shifty, kind, selfish)
    marks.py       lasting marks: choices move where stats settle
    ambitions.py   the life's goal: its steps, its crossroads and fulfilling it
    consequences.py  which earlier choice brought today's event about, what
                   will be remembered, and the turning points of a life
    chains.py      cards that say what they follow on from ("after"),
                   booked for a later day when it happens
    past.py        conditions that look back at what happened earlier in
                   the life ("happened", "not_happened")
    recap.py       the weekly recap of how the life is going
    dates.py       seasons, omens and crazy days (engine.dates.TODAY sets
                   the date)
    voters.py      voter credit and awards
    wishes.py      the character's wants and fears
    possession.py  the possessed voter: one vote secretly turned round
    moments.py     the weekly high-stakes poll, /predict guesses, and who
                   voted for a death
    hexes.py       tokens spent on other players: possess, mute, swap, steal
    voices.py      voices in their head, butting in under a poll
    storyteller.py who tells the life: how often trouble turns up
    thoughts.py    something on their mind: dwelling on a big day leaves a quirk
    town_ties.py   the townsfolk making friends, feuding and courting
    biography.py   the written life story told at death
    tokens.py      players' personal tokens, favour, blessings and curses
    town_stories.py  what the longer stories share: a hidden answer per life
    impostor.py    who's been swapped for an alien: odd moments in the results
    treasure_map.py  the map in four quarters, and where to dig
    society.py     the Order of the Left Spoon: manners and tuts
    wager.py       the neighbour's bet, lost by picking the wrong option
    case_file.py   everything the channel is working out, for /casefile
    mystery.py     the town mystery: a case, its clues and who did it
    memberships.py faction stories: invitations and belonging to a faction
    university.py  students: graduation is always booked
    twilight.py    old age: health scares, frail or hale, the bucket list
    mishaps.py     freak mishaps: a tiny nightly chance of a sudden silly end
    lives.py       achievements, score, epitaphs, new lives
    deaths.py      the death collection: every way the game's lives ended
    cards.py       checks every event card when the engine loads
    helpers.py     small helpers
    types.py       the shapes of cards, the character, results and data
                   tables (type hints only)
"""

from . import dates
from .ambitions import *
from .biography import *
from .cards import *
from .case_file import *
from .cast import *
from .chains import *
from .conditional_stats import *
from .conduct import *
from .consequences import *
from .crossovers import *
from .daily import *
from .data.achievements import ACHIEVEMENTS, ACHIEVEMENTS_BY_ID
from .data.ambitions import AMBITIONS
from .data.cast import BUNNY, BUNNY_RELIEF_CUT, BUNNY_TAUNT_PENALTY, CAST
from .data.constants import *
from .data.crossovers import CROSSOVERS, REACTION_TRIGGERS
from .data.disasters import DISASTERS
from .data.emojis import EMOJI
from .data.experiences import EXPERIENCES
from .data.factions import FACTIONS
from .data.forms import FORMS
from .data.hedge_war import *
from .data.home import *
from .data.investments import POTS
from .data.memberships import AGE_TO_BE_INVITED, MEMBERSHIPS, STORY_STARTED
from .data.moodlets import COMBOS, MOODLETS
from .data.mutations import MUTATIONS
from .data.mystery import CASES, FACTS, MYSTERY_CARDS, SUSPECTS
from .data.personality import PERSONALITY
from .data.places import HOME, PLACES
from .data.portraits import PORTRAITS
from .data.storytellers import STORYTELLERS
from .data.thoughts import THOUGHTS
from .data.tokens import (
    BLESSINGS,
    CURSES,
    HEXES,
    INTERACTIONS_TO_GET_TOKEN,
    LOUD_VOTE_WEIGHT,
    NAMEABLE,
    PERSONAL_TOKENS_MAX,
    PERSONAL_TOKENS_TO_GET_COMMUNITY_TOKEN,
    ROLL_TO_BREAK_CURSES,
    SPELLS,
    SPONSOR_BONUS,
)
from .data.town_stories import *
from .data.town_ties import TOWN_FOLK
from .data.traits import TRAITS
from .data.voices import VOICES
from .data.wanted import HUNTERS
from .data.wishes import FEARS, WANTS
from .data.witch import WITCH_FLAG
from .dates import *
from .day import *
from .deaths import *
from .demon import *
from .depression import *
from .disasters import *
from .doors import *
from .echoes import *
from .effects import *
from .event_draw import *
from .experiences import *
from .factions import *
from .growth import *
from .hedge_war import *
from .helpers import *
from .henchperson import *
from .hexes import *
from .home import *
from .impostor import *
from .injuries import *
from .investments import *
from .items import *
from .lives import *
from .marks import *
from .meltdowns import *
from .memberships import *
from .menus import *
from .mishaps import *
from .modifiers import *
from .moments import *
from .moodlets import *
from .mutations import *
from .mystery import *
from .names import *
from .options import *
from .partner import *
from .past import *
from .personality import *
from .phoenix_amulet import *
from .places import *
from .portraits import *
from .possession import *
from .recap import *
from .rolls import *
from .society import *
from .song_contest import *
from .stages import *
from .storyteller import *
from .thoughts import *
from .tokens import *
from .town_stories import *
from .town_ties import *
from .treasure_map import *
from .twilight import *
from .types import *
from .university import *
from .voices import *
from .voters import *
from .wager import *
from .wanted import *
from .wishes import *
from .witch import *

# The date is changed with engine.dates.TODAY: a copy here would do
# nothing, so don't offer one.
del TODAY  # noqa: F821 -- TODAY comes from the star import above
