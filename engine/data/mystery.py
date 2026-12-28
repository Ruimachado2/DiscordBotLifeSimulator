"""
The town mystery (engine/mystery.py): one case in every life that has the
police puzzled, and six suspects the channel can work through.

Which case it is, and who did it, are picked from the life's fate seed. The
clues are always true, and any two suspects differ in at least one of the
three facts (SUSPECTS), so all three clues always leave exactly one of them.

A new suspect must be someone in the cast with one name for good
(data/cast.py), and needs facts nobody else has, a confession in every case
and options on the accusation cards (events/mystery/_accuse.py).
"""

from ..types import MysteryCase, Suspect

# The case opens on a day between these, picked per life.
MYSTERY_FIRST_DAY, MYSTERY_LAST_DAY = 20, 60
# Days from one part of the investigation to the next.
DAYS_BETWEEN_MYSTERY_CARDS = 3

# The cards in order (events/mystery/), booked by engine/mystery.py. The
# last only happens when the first accusation didn't settle it.
MYSTERY_CARDS = (
    "mystery_opens",
    "mystery_scene",
    "mystery_street",
    "mystery_incident_room",
    "mystery_accusation",
    "mystery_second_accusation",
)

MYSTERY_OPEN = "mystery_open"
MYSTERY_SOLVED = "mystery_solved"
MYSTERY_UNSOLVED = "mystery_unsolved"

# A clue is a "clue_<fact>" flag. A card can also give "clue_any": one
# they haven't found yet (used up at once).
CLUE_PREFIX = "clue_"
ANY_CLUE = "clue_any"

# How much less a wrongly accused person who knows the character likes them.
WRONG_ACCUSATION_OPINION = "-2"

# Each fact: what the case file says about a suspect, and the clue that
# points to it, by its two values.
FACTS: dict[str, dict[str, tuple[str, str]]] = {
    "shoes": {
        "big": ("big shoes", "The footprints are enormous. Whoever it was takes big shoes."),
        "small": ("small shoes", "The footprints are tiny. Whoever it was takes small shoes."),
    },
    "hand": {
        "left": (
            "left-handed",
            "The note left behind says SORRY, smudged the way only a left-hander smudges.",
        ),
        "right": (
            "right-handed",
            "The note left behind says SORRY, without a smudge: written by a right-hander.",
        ),
    },
    "hours": {
        "early": (
            "early bird",
            "It was done at six in the morning, when no night owl is ever awake.",
        ),
        "late": (
            "night owl",
            "It was done at three in the morning, when every early bird was fast asleep.",
        ),
    },
}

# By their role in the cast (data/cast.py).
SUSPECTS: dict[str, Suspect] = {
    "neighbour": {"shoes": "small", "hand": "right", "hours": "late"},
    "baker": {"shoes": "small", "hand": "left", "hours": "early"},
    "vendor": {"shoes": "big", "hand": "left", "hours": "late"},
    "magician": {"shoes": "small", "hand": "left", "hours": "late"},
    "fixer": {"shoes": "big", "hand": "right", "hours": "early"},
    "librarian": {"shoes": "small", "hand": "right", "hours": "early"},
}

# "name", "story" and "scene" fill {case}, {case_story} and {case_scene} on
# the cards. The confession is told when the truth comes out.
CASES: dict[str, MysteryCase] = {
    "marrow": {
        "name": "The Marrow Murder",
        "story": (
            "Colossus, the mayor's prize marrow, has been found in the greenhouse with a "
            "cake fork in his side. He was four stone and had his own chair"
        ),
        "scene": "the mayor's greenhouse",
        "confessions": {
            "neighbour": "He'd watched the marrow through his telescope for weeks, and he was sure it was watching back.",
            "baker": "She only wanted to see if it was ready for the oven. It was.",
            "vendor": "He needed a new flavour. Marrow Ripple is now half price.",
            "magician": "It was meant to be the marrow sawn in half. He'd practised everything but the second half.",
            "fixer": "Somebody told her it was leaking. She was testing the pressure.",
            "librarian": "The mayor had pressed the marrow's leaves in a library book. She regrets nothing, quietly.",
        },
    },
    "minute": {
        "name": "The Missing Minute",
        "story": (
            "Somebody has stolen ten past four. The town hall clock goes from nine minutes "
            "past to eleven minutes past, and three people have missed the same bus"
        ),
        "scene": "the clock tower",
        "confessions": {
            "neighbour": "He'd wanted one minute a day when nobody on the street did anything he had to write down.",
            "baker": "Her sponge needed one more minute, so she went and got one.",
            "vendor": "He keeps it in the freezer with the others. He wouldn't say how many others.",
            "magician": "He made it vanish in front of a full room, and has been trying to bring it back ever since.",
            "fixer": "It was squeaking. She took it home to oil it and it's been on her bench since.",
            "librarian": "It was overdue. She has stamped it, and it may be borrowed for up to three weeks.",
        },
    },
    "founder": {
        "name": "The Vanishing Founder",
        "story": (
            "The bronze statue of the town's founder has gone from the square. Only his "
            "boots are left, still bolted down, and a pigeon who won't make a statement"
        ),
        "scene": "the town square",
        "confessions": {
            "neighbour": "The statue blocked his view of the bench. He has it in the shed, facing the wall.",
            "baker": "He looked cold. He's in her front room with a blanket and a slice of lemon drizzle.",
            "vendor": "He'd stood in the queue for two hundred years without ordering. It was only fair to give him a lift.",
            "magician": "It was the best trick of his life, and he hasn't the faintest idea where it went.",
            "fixer": "She'd noticed a wobble. He's fixed now, and he waves.",
            "librarian": "The founder still has a library card, and a book out. They're discussing it.",
        },
    },
    "shoes": {
        "name": "The Left Shoe Affair",
        "story": (
            "Every left shoe on the street has gone in one night. Forty right shoes are left, "
            "in a neat row, and everybody is walking in circles"
        ),
        "scene": "the row of shoes",
        "confessions": {
            "neighbour": "He'd noticed that everybody's left heel was worn down, and he wanted to know what they'd been leaning on.",
            "baker": "She needed something to prop up forty very small shelves. She'll give them back with a bun in each.",
            "vendor": "They were the right shape for a new sort of cone. Nobody has bought one.",
            "magician": "It was the rabbit trick. He'd asked for a volunteer's shoe and it got out of hand.",
            "fixer": "She was making them match the right ones. They were never quite the same, she says. Look closely.",
            "librarian": "They squeaked. The right ones know better.",
        },
    },
    "bell": {
        "name": "The Case of the Mooing Bell",
        "story": (
            "Since yesterday the church bell doesn't ring. It moos. The vicar has been milked "
            "by mistake, and nobody knows when it's ten o'clock"
        ),
        "scene": "the bell tower",
        "confessions": {
            "neighbour": "He'd swapped it so he'd always know which bell he was hearing. There's only one bell.",
            "baker": "She'd left a cream cake up there to set. The bell must have picked it up from the cream.",
            "vendor": "He traded the ring for a tub of vanilla. The ring's on his van now. Listen for it.",
            "magician": "He'd borrowed the 'ding' for a trick and put back the wrong noise.",
            "fixer": "It was cracked, and she mended it with what she had. What she had was off a cow.",
            "librarian": "She'd asked it, twice, to keep its voice down. A moo is lower.",
        },
    },
    "cheese": {
        "name": "The Hollow Cheese",
        "story": (
            "The Great Cheese, made for the fête and as big as a car, has been eaten from the "
            "inside. The rind's perfect. There's a small door in it, and a doormat"
        ),
        "scene": "the cheese tent",
        "confessions": {
            "neighbour": "It was the only place on the green with a view of everybody. He had to make room for the telescope.",
            "baker": "She'd only wanted a crumb for a scone. Then she'd wanted another crumb, for another scone.",
            "vendor": "He'll say only that there's a new flavour, and that you might not want to know the old one.",
            "magician": "He'd meant to jump out of it at the opening. He got peckish waiting.",
            "fixer": "It needed more air in it, she says. It's a much better cheese now. There's just less of it.",
            "librarian": "It was quiet in there. She'd finished her sandwiches, and then she'd finished her chapter.",
        },
    },
}
