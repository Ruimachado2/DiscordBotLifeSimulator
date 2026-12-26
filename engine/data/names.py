"""
Names for the people and pets in the character's life. Cards can write
{name}, {partner}, {lover}, {child}, {pet} and {friend}; the engine
fills them in (engine/names.py). Names are picked when someone joins
the character's life and kept until they leave. These are deliberately
names that fit anyone.
"""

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
    # The recurring cast (data/cast.py); cards need a "cast" condition.
    "rival": "your rival",
    "neighbour": "the neighbour",
    "mentor": "your mentor",
    "ex": "your ex",
    "bunny": "the man in the bunny suit",
    "clown": "the porcelain clown",
    "hamster": "Gerald",
    "tree": "the talking tree",
    "reporter": "Gary",
    "scientist": "the scientist",
    "witch": "the witch",
    # The henchperson (data/henchperson.py); cards need the has_henchperson flag.
    "hench": "your henchperson",
}
