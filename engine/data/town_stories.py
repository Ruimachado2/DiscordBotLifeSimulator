"""
The town's longer stories where the channel has something to work out,
and the hidden answer each life gives them (engine/town_stories.py):

    mystery        who did it (data/mystery.py)
    impostor       who in town has been swapped for an alien
    treasure_map   where the treasure is buried
    society        the manners the Order expects, which nobody explains
    long_con       whether the charming stranger is honest

The wager with the neighbour is here too: it has no hidden answer, only
something the channel mustn't do for a while.
"""

from ..types import Wager
from .mystery import SUSPECTS

# -----------------------------------
# THE IMPOSTOR (events/impostor/)
# -----------------------------------

IMPOSTOR_ABOUT = "impostor_about"
IMPOSTOR_CONFRONTATION = "impostor_confrontation"
# "impostor_slip_4": how many slips the results have shown so far.
SLIP_COUNT_PREFIX = "impostor_slip_"
# The chance of a slip on any ordinary day until all have been seen.
SLIP_CHANCE = 0.5
IMPOSTOR_RULE = (
    "Anybody can have **one** odd moment. Whoever has been swapped will have **two**. "
    "Watch the daily results: nobody is writing them down for you."
)

# Slips by role in the cast (data/cast.py). An innocent person has one of
# theirs, whoever has been swapped has two.
SLIPS: dict[str, list[str]] = {
    "neighbour": [
        "Mr Pemberton was seen looking through his telescope from the wrong end, for an hour, taking notes.",
        "Mr Pemberton walked past an open window without looking in.",
        "Mr Pemberton told the bus stop 'good morning' and waited for an answer.",
    ],
    "baker": [
        "Doreen offered you a biscuit. One. She has never offered one.",
        "Doreen was asked about the people at number 12 and said she had no opinion.",
        "Doreen poured the milk in first, then the tea, then more milk, then the biscuit.",
    ],
    "postie": [
        "Mrs Dallow delivered a letter to a tree, and got the number right.",
        "Mrs Dallow barked at a dog. The dog seemed satisfied.",
        "Mrs Dallow rang the bell, handed over the post and said 'You are the post now'.",
    ],
    "cook": [
        "Mrs Crumb asked you what you'd like. She has never had to ask.",
        "Mrs Crumb served the gravy in a glass, with a straw and an umbrella.",
        "Mrs Crumb was seen weighing one pea, and then writing to somebody about it.",
    ],
    "fixer": [
        "Big Sue tried to loosen a screw by asking it politely.",
        "Big Sue mended a gate and it worked exactly the way gates do.",
        "Big Sue held a spanner to her ear, nodded and said she'd call back.",
    ],
    "magician": [
        "Maurice did a card trick, and it worked. He didn't look surprised.",
        "Maurice pulled a rabbit from his hat and introduced himself to it.",
        "Maurice bowed to a cash machine and waited for the applause.",
    ],
}

# -----------------------------------
# THE TREASURE MAP (events/treasure_map/)
# -----------------------------------

MAP_PIECE_PREFIX = "map_piece_"
TREASURE_HUNTER = "treasure_hunter"
TREASURE_DIG = "treasure_dig"
# The fourth piece is never needed: any three point to one place.
PIECES_TO_READ_THE_MAP = 3

# Each quarter of the map says one thing about the place: what the case
# file calls it, and the line on the map, for no and for yes.
MAP_PIECES: dict[str, tuple[tuple[str, str], tuple[str, str]]] = {
    "north": (
        ("dry", "No water near me, not a drop: bring your own."),
        ("by water", "Mind your boots, for there's water by me."),
    ),
    "south": (
        ("nobody waits there", "Nobody ever stood waiting by me."),
        ("people wait there", "Folk stand by me and wait, and wait."),
    ),
    "east": (
        ("quiet", "Hush. You could hear a leaf think here."),
        ("noisy", "Dig as loud as you like: they'll never hear you."),
    ),
    "west": (
        ("nowhere to sit", "You'll dig standing up, for there's nowhere to sit."),
        ("somewhere to sit", "There's a seat close by for the weary digger."),
    ),
}

# Which of the four are true of each place, in MAP_PIECES order. Every place
# has an even number of them, so any two places differ in at least two and
# any three pieces are enough to tell them all apart.
DIG_SITES: dict[str, tuple[str, tuple[int, int, int, int]]] = {
    "pier": ("Little Bracing pier", (1, 1, 1, 1)),
    "library": ("the library garden", (0, 1, 0, 1)),
    "junction": ("the platform at Muddle Junction", (0, 1, 1, 0)),
    "pub": ("the beer garden of the Dog and Duck", (0, 0, 1, 1)),
    "pond": ("the goose pond", (1, 0, 1, 0)),
    "woods": ("the woods by the altar", (0, 0, 0, 0)),
}

# -----------------------------------
# THE ORDER OF THE LEFT SPOON (events/society/)
# -----------------------------------

SOCIETY_INVITED = "society_invited"
SOCIETY_MEETINGS = ("society_first_meeting", "society_second_meeting", "society_third_meeting")

# Days from one meeting to the next.
DAYS_BETWEEN_MEETINGS = 3

# The manners a guest can try: hat, knocks, hand. One of them is right.
MANNERS: dict[str, tuple[str, str, str]] = {
    "on_once_right": ("hat on", "one knock", "right hand"),
    "on_twice_left": ("hat on", "two knocks", "left hand"),
    "on_twice_right": ("hat on", "two knocks", "right hand"),
    "off_once_left": ("hat off", "one knock", "left hand"),
    "off_once_right": ("hat off", "one knock", "right hand"),
    "off_twice_left": ("hat off", "two knocks", "left hand"),
}

# -----------------------------------
# THE CHARMING STRANGER (events/long_con/)
# -----------------------------------

# What gives him away, one for each of the three cards ({con_sign_1}...).
CON_SIGNS: dict[str, list[list[str]]] = {
    "honest": [
        [
            "He writes you a receipt before you've asked, and spells your name right.",
            "He tells you, unasked, the one time it all went wrong, and how much he lost.",
        ],
        [
            "He asks twice whether you can spare it, and looks as if he'd mind if you couldn't.",
            "The café owner says hello to him by name, and he settles last week's bill.",
        ],
        [
            "He gives you his mother's phone number. She answers, and she has a lot to say about him.",
            "'Sleep on it,' he says. 'It'll still be here next week.' He seems to mean it.",
        ],
    ],
    "crook": [
        [
            "You ask for a receipt. 'Between friends?' he says, and looks so hurt that you apologise.",
            "He's never once lost money, he says. Not once. He says it a third time.",
        ],
        [
            "He knows exactly what's in your savings. You don't remember telling him.",
            "The café owner calls him Mr Pellworth. 'A nickname,' he says, and pays with your tenner.",
        ],
        [
            "It has to be today, he says. It had to be today last week as well.",
            "His suitcase is by the door. He says he just likes to have it near.",
        ],
    ],
}

# -----------------------------------
# THE WAGER (events/wager/)
# -----------------------------------

WAGER_PREFIX = "wager_"
WAGER_ON = "wager_on"
WAGER_DAYS = 10
WAGER_HALFWAY_DAY = 5
WAGER_HALFWAY_CARD = "wager_halfway"
WAGER_STAKE_PER_DAY = 10
WAGER_LOSS = 30
# Doubling at the halfway card multiplies the stake and the loss by this.
WAGER_DOUBLED_FACTOR = 2
WAGER_DOUBLED = "wager_doubled"
WAGER_CASHED_OUT = "wager_cashed_out"
WAGER_WON = "wager_won"

# What the character has sworn not to do; "caught" is said when it goes wrong.
WAGERS: dict[str, Wager] = {
    "spend": {
        "promise": "not to pick anything that costs money",
        "caught": "Money was spent.",
    },
    "hard": {
        "promise": "not to pick anything marked hard",
        "caught": "That was a hard one.",
    },
    "easy": {
        "promise": "not to take the easy way: nothing marked easy",
        "caught": "That was the easy way.",
    },
}

# -----------------------------------
# THE HIDDEN ANSWERS
# -----------------------------------

# Every answer a story can have, by its cards' category. An option's
# "answer" must be one of these.
ANSWERS: dict[str, list[str]] = {
    "mystery": sorted(SUSPECTS),
    "impostor": sorted(SLIPS),
    "treasure_map": sorted(DIG_SITES),
    "society": sorted(MANNERS),
    "long_con": sorted(CON_SIGNS),
}
