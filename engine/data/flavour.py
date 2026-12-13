"""
Flavour that doesn't need event cards: omens, crazy days, seasons,
names for the people and pets in the character's life, and epitaphs.

The engine uses these; edit the lists here to add more.
"""

from collections.abc import Callable

from ..types import Character, CrazyDay, DateRule, LifeRecord, Omen, Season

# -----------------------------------
# OMENS
# -----------------------------------
# Some days start with an omen: a bonus or penalty to every roll that
# day. OMEN_CHANCE is how often a normal day gets one. Each omen has an
# id, an emoji, a name, a line of text and a modifier.
#
# Most omens are gentle (+-1 or 2). Wild ones ("wild": True) are huge and
# ignore the usual +-5 cap on roll modifiers; "weight" makes an omen
# rarer (default 1: a weight of 0.25 is drawn a quarter as often).

OMEN_CHANCE = 0.2

OMENS: list[Omen] = [
    {
        "id": "mercury_retrograde",
        "emoji": "🪐",
        "name": "Mercury is in retrograde",
        "text": "Nothing goes to plan today.",
        "modifier": -1,
    },
    {
        "id": "black_cat",
        "emoji": "🐈‍⬛",
        "name": "A black cat crossed the path",
        "text": "It looked very pleased with itself.",
        "modifier": -1,
    },
    {
        "id": "broken_mirror",
        "emoji": "🪞",
        "name": "A mirror broke this morning",
        "text": "Seven years of bad luck, starting now.",
        "modifier": -2,
    },
    {
        "id": "spilled_salt",
        "emoji": "🧂",
        "name": "Somebody spilled the salt",
        "text": "Nobody threw any over their shoulder.",
        "modifier": -1,
    },
    {
        "id": "lucky_socks",
        "emoji": "🧦",
        "name": "Lucky socks day",
        "text": "The good socks were clean. Anything is possible.",
        "modifier": 1,
    },
    {
        "id": "four_leaf_clover",
        "emoji": "🍀",
        "name": "A four-leaf clover",
        "text": "Found in the lawn, right by the bins.",
        "modifier": 2,
    },
    {
        "id": "rainbow",
        "emoji": "🌈",
        "name": "A double rainbow",
        "text": "It means something. Probably something good.",
        "modifier": 1,
    },
    {
        "id": "bird_poo",
        "emoji": "🐦",
        "name": "A bird pooed on your head",
        "text": "Apparently that's lucky.",
        "modifier": 1,
    },
    {
        "id": "fortune_cookie",
        "emoji": "🥠",
        "name": "An ominous fortune cookie",
        "text": "It said 'Oh no.' and nothing else.",
        "modifier": -1,
    },
    {
        "id": "great_hair",
        "emoji": "💇",
        "name": "A great hair day",
        "text": "Confidence is through the roof.",
        "modifier": 1,
    },
    # Wild omens.
    {
        "id": "cursed_doll",
        "emoji": "🪆",
        "name": "A cursed doll on the doorstep",
        "text": "It wasn't there yesterday. It is smiling. Everything will go wrong.",
        "modifier": -5,
        "wild": True,
        "weight": 0.25,
    },
    {
        "id": "every_mirror",
        "emoji": "💥",
        "name": "Every mirror in town broke at once",
        "text": "Scientists can't explain it. Bad luck experts are thrilled.",
        "modifier": -4,
        "wild": True,
        "weight": 0.25,
    },
    {
        "id": "shooting_star",
        "emoji": "🌠",
        "name": "A shooting star granted a wish",
        "text": "Nobody remembers making the wish. It came true anyway.",
        "modifier": 5,
        "wild": True,
        "weight": 0.25,
    },
    {
        "id": "pigeon_bow",
        "emoji": "🕊️",
        "name": "The pigeons bowed",
        "text": "Every pigeon in the square bowed at once. You are chosen.",
        "modifier": 4,
        "wild": True,
        "weight": 0.25,
    },
]

# Dates that always have their own omen: (month, day or None, weekday or
# None) -> omen. Friday the 13th is (None, 13, 4): any month, the 13th,
# a Friday (Monday is 0).
DATE_OMENS: list[tuple[DateRule, Omen]] = [
    (
        (None, 13, 4),
        {
            "id": "friday_13th",
            "emoji": "🔪",
            "name": "Friday the 13th",
            "text": "Everyone is being very careful today.",
            "modifier": -2,
        },
    ),
    (
        (10, 31, None),
        {
            "id": "halloween",
            "emoji": "🎃",
            "name": "Halloween night",
            "text": "Something spooky is in the air.",
            "modifier": -3,
        },
    ),
    (
        (10, None, None),
        {
            "id": "halloween",
            "emoji": "🎃",
            "name": "Halloween month",
            "text": "It's spooky season",
            "modifier": -1,
        },
    ),
    (
        (1, 1, None),
        {
            "id": "new_year",
            "emoji": "🎆",
            "name": "New Year's Day",
            "text": "Fresh starts and good intentions.",
            "modifier": 3,
        },
    ),
    (
        (4, 1, None),
        {
            "id": "april_fools",
            "emoji": "🤡",
            "name": "April Fools' Day",
            "text": "Nothing is quite what it seems.",
            "modifier": 1,
        },
    ),
]


# -----------------------------------
# CRAZY DAYS
# -----------------------------------
# On a crazy day the Discord bot runs a poll every couple of hours
# instead of its usual pace (the hours are in game/schedule.py). Some
# dates are always crazy: (month, day or None, weekday or None), as in
# DATE_OMENS. Any other date is crazy by chance, CRAZY_DAY_CHANCE of
# the time (drawn from the date, so it's the same however often it's
# asked and can be announced the day before).

CRAZY_DAY_CHANCE = 1 / 30

CRAZY_DAY: CrazyDay = {
    "id": "random",
    "emoji": "🌀",
    "name": "Crazy Day",
    "text": "The universe has had too much coffee.",
}

CRAZY_DATES: list[tuple[DateRule, CrazyDay]] = [
    (
        (None, 13, 4),
        {
            "id": "friday_13th",
            "emoji": "🔪",
            "name": "Friday the 13th",
            "text": "Bad luck comes thick and fast.",
        },
    ),
    (
        (10, 31, None),
        {
            "id": "halloween",
            "emoji": "🎃",
            "name": "Halloween",
            "text": "The spirits won't sit still.",
        },
    ),
    (
        (12, 31, None),
        {
            "id": "new_years_eve",
            "emoji": "🥳",
            "name": "New Year's Eve",
            "text": "One last wild day before the year is out.",
        },
    ),
    (
        (4, 1, None),
        {
            "id": "april_fools",
            "emoji": "🤡",
            "name": "April Fools' Day",
            "text": "Nothing is quite what it seems.",
        },
    ),
]


# -----------------------------------
# SEASONS
# -----------------------------------
# Real-world dates make some kinds of event more likely. Each season has
# a test on the date and a weight multiplier per event category.

SEASONS: list[Season] = [
    {
        "id": "winter",
        "emoji": "❄️",
        "name": "Deep winter",
        "when": lambda d: d.month in (1, 2) and not (d.month == 2 and 8 <= d.day <= 15),
        "categories": {"home_life": 1.5, "crisis": 1.25},
    },
    {
        "id": "spring",
        "emoji": "🌷",
        "name": "Spring fever",
        "when": lambda d: d.month in (3, 4, 5),
        "categories": {"dating_disasters": 1.5, "pets_and_animals": 1.5, "neighbours": 1.5},
    },
    {
        "id": "spooky",
        "emoji": "🎃",
        "name": "Spooky season",
        "when": lambda d: d.month == 10,
        "categories": {
            "supernatural": 2,
            "werewolf": 2,
            "vampire": 2,
            "zombie": 2,
            "frog": 1.5,
            "alien_abduction": 1.5,
        },
    },
    {
        "id": "valentines",
        "emoji": "💘",
        "name": "Valentine's week",
        "when": lambda d: d.month == 2 and 8 <= d.day <= 15,
        "categories": {"dating_disasters": 3, "relationships": 2},
    },
    {
        "id": "festive",
        "emoji": "🎄",
        "name": "Festive season",
        "when": lambda d: d.month == 12,
        "categories": {
            "family_chaos": 2,
            "relationships": 1.5,
            "home_life": 1.5,
            "food_disasters": 1.5,
        },
    },
    {
        "id": "summer",
        "emoji": "☀️",
        "name": "Summer holidays",
        "when": lambda d: d.month in (7, 8),
        "categories": {"travel_mishaps": 2, "sports_and_competitions": 1.5},
    },
    {
        "id": "back_to_school",
        "emoji": "🎒",
        "name": "Back to school",
        "when": lambda d: d.month == 9,
        "categories": {"school": 2, "college": 2},
    },
]


# -----------------------------------
# NAMES
# -----------------------------------
# Cards can write {name}, {partner}, {lover}, {child}, {pet} and {friend}; the
# engine fills them in. Names are picked when someone joins the
# character's life and kept until they leave. These are deliberately
# names that fit anyone.

PEOPLE_NAMES = [
    "Alex",
    "Sam",
    "Jordan",
    "Robin",
    "Charlie",
    "Jamie",
    "Morgan",
    "Riley",
    "Taylor",
    "Casey",
    "Frankie",
    "Kit",
    "Quinn",
    "Rowan",
    "Sasha",
    "Jules",
    "Max",
    "Avery",
    "Drew",
    "Billie",
    "Nico",
    "Ellis",
    "Remy",
    "Sky",
    "Lou",
    "Harley",
    "Indie",
    "Marley",
    "Ari",
    "Kai",
    "Noa",
    "Toni",
    "Reese",
    "Dani",
    "Jesse",
    "Bobbie",
    "Ash",
    "Eden",
]

PET_NAMES = [
    "Pickles",
    "Noodle",
    "Sir Fluffington",
    "Meatball",
    "Captain Whiskers",
    "Turnip",
    "Pudding",
    "Mr Wobbles",
    "Sprout",
    "Gravy",
    "Toast",
    "Princess Chaos",
    "Bean",
    "Nugget",
    "Admiral Snuggles",
    "Crumpet",
]

# What a placeholder becomes when nobody fits it (cards should check
# the character has a partner before writing {partner}, but just in case).
NAME_FALLBACKS: dict[str, str] = {
    "name": "you",
    "partner": "your partner",
    "child": "your kid",
    "pet": "your pet",
    "friend": "your best friend",
    "lover": "your lover",
}


# -----------------------------------
# EPITAPHS
# -----------------------------------
# When a life ends the community votes on an epitaph from three
# candidates: up to two that fit this life (a test on the character
# and the life record, and a text), the rest from GENERIC_EPITAPHS. Texts can use {name}, {partner}, {lover},
# {age}, {children} and {pets}.

EPITAPHS: list[tuple[Callable[[Character, LifeRecord], bool], str]] = [
    # Creatures.
    (lambda c, life: "was_vampire" in c["flags"], "Bit off more than they could chew."),
    (lambda c, life: "was_vampire" in c["flags"], "Avoided garlic. Couldn't avoid everything."),
    (lambda c, life: "was_werewolf" in c["flags"], "Howled at their last moon."),
    (lambda c, life: "was_frog" in c["flags"], "Once a frog. Kissed and never forgot it."),
    (lambda c, life: "was_zombie" in c["flags"], "Died twice. Counting it as a win."),
    # Family.
    (lambda c, life: c["partner"] == "married", "Loved by {partner}, tolerated by everyone else."),
    (lambda c, life: c["lovers"] >= 2, "Loved by many. On a strict rota."),
    (
        lambda c, life: c["lovers"] >= 1 and c["partner"] != "single",
        "{partner} and {lover} finally met. At the funeral.",
    ),
    (lambda c, life: c["children"] >= 3, "{children} kids. Zero regrets. Some regrets."),
    (lambda c, life: c["children"] >= 1, "Survived parenthood. Mostly."),
    (lambda c, life: c["pets"] >= 2, "The pets were in charge the whole time."),
    (lambda c, life: c["pets"] >= 1, "{pet} will miss the treats."),
    # How it ended.
    (lambda c, life: "old age" in (c["cause_of_death"] or ""), "Went peacefully. Eventually."),
    (
        lambda c, life: "stress" in (c["cause_of_death"] or "").lower(),
        "Finally, some peace and quiet.",
    ),
    (
        lambda c, life: "community chose" in (c["cause_of_death"] or ""),
        "Should have voted differently.",
    ),
    (
        lambda c, life: "community chose" in (c["cause_of_death"] or ""),
        "It seemed like a good idea at the time.",
    ),
    # Age.
    (lambda c, life: c["age"] < 25, "Lived fast. Very fast. Too fast."),
    (lambda c, life: c["age"] >= 90, "Outlived everyone's expectations, including their own."),
    (lambda c, life: c["age"] >= 100, "Refused to leave the party."),
    # Stats.
    (lambda c, life: c["money"] >= 1000, "Couldn't take it with them. Tried anyway."),
    (lambda c, life: c["money"] < 0, "Still owes everyone money."),
    (lambda c, life: c["intelligence"] >= 80, "Knew everything except when to stop."),
    (lambda c, life: c["social"] >= 80, "Never met a stranger. Or a quiet evening."),
    (lambda c, life: c["happiness"] >= 80, "Smiled through all of it."),
    (lambda c, life: c["happiness"] <= 25, "Never really got the hang of it."),
    (lambda c, life: c["stress"] >= 70, "Worried about this exact moment for years."),
    (lambda c, life: len(life["achievements"]) >= 5, "Collected achievements like stamps."),
]

# Epitaphs that fit anyone, used when too few of the above fit.
GENERIC_EPITAPHS = [
    "They tried their best. You didn't always help.",
    "Here lies {name}. Ask the community what happened.",
    "Gone, but not forgotten. Well, partly forgotten.",
    "Lived to {age}, mostly by accident.",
    "Do not disturb. Seriously.",
]

# How many epitaphs the community chooses between.
EPITAPH_CHOICES = 3
