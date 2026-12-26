"""
Places: where the character is. Most of a life happens at home, but a
few cards send them somewhere else for a while (engine/places.py has the
rules).

While the character is away, only cards with that "place" are drawn,
home cards wait (no meltdowns, shop or activities either), and the place
works like a trait: its checks help or hurt rolls and its daily changes
happen every day.

    "id": {
        "name": "Shown to players",
        "emoji": "...",
        "description": "What being there does, in a few words",
        "checks": {"social": -2},   # (optional) roll changes, like a trait
        "daily": {"stress": 1},     # (optional) every day while there
        "abroad": True,             # (optional) life at home goes on: the
                                    # home job pays nothing and is lost after
                                    # DAYS_AWAY_TO_LOSE_JOB, and the family is missed
        "time_stands_still": True,  # (optional) no time passes at home: no
                                    # ageing, wages, rent or family costs,
                                    # and follow-ups at home wait
        "in_their_head": True,      # (optional) they never really left, so
                                    # nobody welcomes them home
    }

Cards send the character with "sets": {"place": "flumpania"} and bring
them back with {"place": "home"}. "conditions": {"days_away": {"min": 5}}
counts the days since they arrived.
"""

from ..types import Place

HOME = "home"

PLACES: dict[str, Place] = {
    HOME: {
        "name": "Home",
        "emoji": "🏠",
        "description": "Where life usually happens",
    },
    # The Grand Duchy of Flumpania (events/flumpania/), reached by the
    # wrong flight. Life at home carries on without the character, so
    # staying long costs the job; a visa runs out, and a citizenship
    # lets them stay for good.
    "flumpania": {
        "name": "Abroad in Flumpania",
        "emoji": "🦢",
        "description": "A foreigner in a land of three words and soup: -2 on social rolls",
        "checks": {"social": -2},
        "daily": {"stress": -1},
        "abroad": True,
    },
    # Lintwold, the land behind the coats (events/lintwold/), reached
    # through the back of a wardrobe. Time stands still at home, and the
    # only way out opens after a few days.
    "lintwold": {
        "name": "Lost in Lintwold",
        "emoji": "🧥",
        "description": "Behind the coats, where time stands still at home and the way out is hidden",
        "checks": {"intelligence": -1},
        "daily": {"stress": 1},
        "time_stands_still": True,
        # There's no sun behind the coats: a mutant who lives on it wilts.
        "wilts": {"mut_photosynthesis": {"health": -4}},
    },
    # Galactic Services (events/galactic_services/), the alien motorway
    # services and mall, reached by being left behind there (a natural 1 in
    # some alien cards). Life at home carries on without the character, and
    # the way out is a shuttle that only runs after a few days.
    "galactic_services": {
        "name": "Stranded at Galactic Services",
        "emoji": "⛽",
        "description": "A service station the size of a moon, with a mall, no windows and no clear way home: -1 on social rolls, a little stress every day",
        "checks": {"social": -1},
        "daily": {"stress": 1},
        "abroad": True,
    },
    # Thimbledown (events/thimbledown/), a village in the long grass, reached
    # only while miniature. Little folk fight insects and pay in buttons (the
    # "pocket_buttons" flag). A card that makes the character big again must
    # send them home in the same sets.
    "thimbledown": {
        "name": "Down in Thimbledown",
        "emoji": "🪡",
        "description": "A village in the long grass where buttons are money: +1 on fitness rolls",
        "checks": {"fitness": 1},
        "abroad": True,
    },
    # The toadstool dream (events/mushrooms/), from eating the purple
    # mushroom. It's all one afternoon, so no time passes at home, and
    # nobody reacts to them "coming home" as they never left.
    "toadstool_dream": {
        "name": "Away with the mushrooms",
        "emoji": "🍄",
        "description": "Flat on their back in the woods while their mind is somewhere purple",
        "time_stands_still": True,
        "in_their_head": True,
    },
}
