"""
Life experiences: things that have happened to the character and stay
true for the rest of the life, such as learning to drive. They are only
a record: they never change rolls, stats or draws. Cards give one with
{"experiences": ["driving"]} in their sets, and need one (or its
absence) with {"experiences": ["driving"]} or ["-driving"] in their
conditions. The card checker refuses ids that aren't listed here.

name     what players see on the character sheet ("Can drive")
emoji    shown beside it
gained   the line in the day's results when it's gained
lost     the line when a card takes it away ("-driving" in sets)
"""

from ..types import Experience

EXPERIENCES: dict[str, Experience] = {
    "driving": {
        "name": "Can drive",
        "emoji": "🚗",
        "gained": "Learned to drive",
        "lost": "Lost their driving licence",
    },
    "ran_a_10k": {
        "name": "Has run a 10K",
        "emoji": "🏅",
        "gained": "Finished the charity 10K",
        "lost": "Forgot how to run entirely",
    },
    "degree": {
        "name": "Has a degree",
        "emoji": "🎓",
        "gained": "Graduated with a degree",
        "lost": "Had their degree taken back",
    },
    "travelled": {
        "name": "Has seen the world",
        "emoji": "🧳",
        "gained": "Came back from a year of travelling",
        "lost": "Forgot every place they ever went",
    },
    "declared_dead": {
        "name": "Was officially dead",
        "emoji": "🪦",
        "gained": "Was declared legally dead (the paperwork was very firm)",
        "lost": "Was officially un-declared dead",
    },
    "saucer_pilot": {
        "name": "Can fly a saucer",
        "emoji": "🛸",
        "gained": "Learned to fly a flying saucer",
        "lost": "Had their saucer licence confiscated by the Moon",
    },
    "master_baker": {
        "name": "Master baker",
        "emoji": "🥖",
        "gained": "Became a master baker",
        "lost": "Forgot how bread works",
    },
    "juggling": {
        "name": "Can juggle on a unicycle",
        "emoji": "🤹",
        "gained": "Learned to juggle on a unicycle",
        "lost": "Dropped everything for good",
    },
    "been_flumpania": {
        "name": "Has been to Flumpania",
        "emoji": "🦢",
        "gained": "Now knows the way back to Flumpania (see /activity)",
        "lost": "Forgot the way to Flumpania",
    },
    "been_lintwold": {
        "name": "Has been to Lintwold",
        "emoji": "🧥",
        "gained": "Now knows the way back to Lintwold (see /activity)",
        "lost": "Forgot the way to Lintwold",
    },
    "been_galactic_services": {
        "name": "Has been to Galactic Services",
        "emoji": "⛽",
        "gained": "Now knows the way back to Galactic Services (see /activity)",
        "lost": "Forgot the way to Galactic Services",
    },
    "been_year_1987": {
        "name": "Has been to 1987",
        "emoji": "🕺",
        "gained": "Now knows the way back to 1987 (see /activity)",
        "lost": "Forgot the way to 1987",
    },
    "been_thimbledown": {
        "name": "Has been to Thimbledown",
        "emoji": "🪡",
        "gained": "Now knows the way back to Thimbledown (see /activity)",
        "lost": "Forgot the way to Thimbledown",
    },
    "been_goose_court": {
        "name": "Has been to the Goose King's Court",
        "emoji": "👑",
        "gained": "Now knows the way back to the Goose King's Court (see /activity)",
        "lost": "Forgot the way to the Goose King's Court",
    },
    "been_endless_cruise": {
        "name": "Has been to the SS Second Helping",
        "emoji": "🛳️",
        "gained": "Now knows the way back to the SS Second Helping (see /activity)",
        "lost": "Forgot the way to the SS Second Helping",
    },
    "been_toadstool_dream": {
        "name": "Has been to the toadstool dream",
        "emoji": "🍄",
        "gained": "Now knows the way back to the toadstool dream (see /activity)",
        "lost": "Forgot the way to the toadstool dream",
    },
}
