"""
Omens: a bonus or penalty to every roll of the day's poll. Some dates
always have their own; any other day gets a random one OMEN_CHANCE of
the time. The engine uses these (engine/dates.py); edit the lists here
to add more.
"""

from ..types import DateRule, EarnedOmen, Omen

# Each omen has an id, an emoji, a name, a line of text and a modifier.
# The id is saved while a poll is open, so every id must be different
# (the card checker makes sure).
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

# Omens earned by what happened the day before: the next poll always has
# this omen (it beats a random one, not a special date). "after" is a
# "happened" entry as on cards (engine/past.py); "omen" is an id from OMENS.
EARNED_OMENS: list[EarnedOmen] = [
    {
        "after": {
            "event": "rebel_storm_poetry",
            "option": "write_a_happy_poem",
            "outcome": "critical_success",
        },
        "omen": "rainbow",
    },
]

# A date omen for characters with a flag, in place of the usual one for
# that date: (rule, flag, omen). A witch has a very different Friday the
# 13th from everybody else.
FLAG_DATE_OMENS: list[tuple[DateRule, str, Omen]] = [
    (
        (None, 13, 4),
        "witch_powers",
        {
            "id": "witching_friday",
            "emoji": "🐸",
            "name": "A witch's Friday the 13th",
            "text": "The stolen powers have never been so lively.",
            "modifier": 8,
            "wild": True,
        },
    ),
]

# Dates that always have their own omen: (month, day or None, weekday or
# None) -> omen. Friday the 13th is (None, 13, 4): any month, the 13th,
# a Friday (Monday is 0). The first rule that matches wins, so put the
# narrower rules first. A date omen replaces the random one that day.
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
        (2, 14, None),
        {
            "id": "valentines_day",
            "emoji": "💘",
            "name": "Valentine's Day",
            "text": "Love is in the air. So is the pressure.",
            "modifier": 1,
        },
    ),
    (
        (2, 29, None),
        {
            "id": "leap_day",
            "emoji": "🐸",
            "name": "Leap day",
            "text": "A day that barely exists. The usual rules don't apply.",
            "modifier": 4,
            "wild": True,
        },
    ),
    (
        (3, 17, None),
        {
            "id": "st_patricks_day",
            "emoji": "☘️",
            "name": "St Patrick's Day",
            "text": "Everyone is feeling a little bit lucky.",
            "modifier": 2,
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
    (
        (6, 21, None),
        {
            "id": "midsummer",
            "emoji": "🌞",
            "name": "Midsummer",
            "text": "The longest day of the year. Plenty of time to get things right.",
            "modifier": 1,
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
        (11, 5, None),
        {
            "id": "bonfire_night",
            "emoji": "🎇",
            "name": "Bonfire Night",
            "text": "Fireworks all evening. Nobody's nerves are steady.",
            "modifier": -1,
        },
    ),
    (
        (12, 25, None),
        {
            "id": "christmas",
            "emoji": "🎄",
            "name": "Christmas Day",
            "text": "Goodwill to all, and a second helping of pudding.",
            "modifier": 2,
        },
    ),
    (
        (12, 26, None),
        {
            "id": "boxing_day",
            "emoji": "🥴",
            "name": "Boxing Day",
            "text": "Too much pudding. Everything is a bit slow.",
            "modifier": -1,
        },
    ),
]
