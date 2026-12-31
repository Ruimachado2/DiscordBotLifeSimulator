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
    # Townsfolk with something going on (engine/town_ties.py).
    "pal_a": "Mrs Bale",
    "pal_b": "Mr Pemberton",
    "feud_a": "Mr Pemberton",
    "feud_b": "Sensei Kevin",
    "couple_a": "Sensei Kevin",
    "couple_b": "Mrs Bale",
    # Town jobs ({mayor}...): always filled in (data/posts.py).
    "mayor": "Odell",
    "vicar": "Tansley",
    "landlord": "Pugh",
    # A day of the past that a card with "echo" brings up (echoes.py).
    "past_event": "That Business",
    "past_choice": "whatever it was",
    "past_age": "some",
    # The song contest's juries (data/song_contest.py), only on the final's card.
    "jury_scores": "The juries are still adding up",
    "jury_total": "some",
    "jury_most": "plenty",
    "war_record": "too close to call",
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
    "dragon": "the tax inspector",
    "alien": "Znarf",
    "lifter": "Bernadette",
    "postie": "the postie",
    "cook": "the dinner lady",
    "boss": "your boss",
    "lawyer": "Biscuit",
    "librarian": "the head librarian",
    "baker": "Doreen",
    "vampire": "the vampire",
    "vendor": "the ice cream man",
    "wobbles": "Captain Wobbles",
    "fixer": "the handywoman",
    "magician": "the magician",
    # The town mystery (data/mystery.py), only for its own cards.
    "case": "the case",
    "case_story": "Something has happened",
    "case_scene": "the scene of the crime",
    # The charming stranger (data/town_stories.py), only for his own cards.
    "con_sign_1": "He smiles.",
    "con_sign_2": "He smiles again.",
    "con_sign_3": "He's still smiling.",
    # The henchperson (data/henchperson.py); cards need the has_henchperson flag.
    "hench": "your henchperson",
}
