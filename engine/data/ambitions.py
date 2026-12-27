"""
Life ambitions: the goal the channel votes on at 18, and may change at 40
and 65 (cards in events/ambitions/; rules in engine/ambitions.py).

The character's ambition is a trait flag "ambition_<id>" (its name and the
categories it makes likelier are in data/traits.py). Each ambition has
steps, ticked off in any order when one of the step's "any_of"
conditions holds at the end of a day (the same conditions cards use,
engine/options.py). Ticking them all fulfils the ambition.

"crossroads" is the card booked once STEPS_TO_REACH_CROSSROADS steps are
done: a choice about what the ambition is worth.
"""

from ..types import Ambition, Changes

AMBITION_PREFIX = "ambition_"
FULFILLED_PREFIX = "fulfilled_"

STEPS_TO_REACH_CROSSROADS = 2

AMBITION_STEP_REWARD: Changes = {"happiness": 5}
AMBITION_FULFILLED_REWARD: Changes = {"happiness": 15, "stress": -10}

# The card that asks, by the birthday it's booked for.
AMBITION_CARDS = {18: "ambition_young", 40: "ambition_midlife", 65: "ambition_late"}

# Days after the birthday (the University Decision comes first at 18).
AMBITION_CARD_WAIT_DAYS = 1

AMBITIONS: dict[str, Ambition] = {
    "fortune": {
        "emoji": "💎",
        "name": "Make a fortune",
        "crossroads": "ambition_fortune_crossroads",
        "steps": [
            {"name": "Earn a wage", "any_of": [{"flags": ["has_job"]}]},
            {"name": "Have 200 money saved", "any_of": [{"money": {"min": 200}}]},
            {"name": "Have 500 money saved", "any_of": [{"money": {"min": 500}}]},
            {"name": "Have 1000 money saved", "any_of": [{"money": {"min": 1000}}]},
        ],
    },
    "family": {
        "emoji": "🏡",
        "name": "Raise a family",
        "crossroads": "ambition_family_crossroads",
        "steps": [
            {"name": "Find someone", "any_of": [{"partner": ["dating", "married"]}]},
            {"name": "Leave the parents' house", "any_of": [{"living": ["shared", "own_place"]}]},
            {"name": "Get married", "any_of": [{"partner": "married"}]},
            {"name": "Have a child", "any_of": [{"children": {"min": 1}}]},
        ],
    },
    "town": {
        "emoji": "🎗️",
        "name": "Be the pride of the town",
        "crossroads": "ambition_town_crossroads",
        "steps": [
            {"name": "Be liked by the neighbours", "any_of": [{"rep": {"neighbours": {"min": 3}}}]},
            {"name": "Be liked by the council", "any_of": [{"rep": {"council": {"min": 3}}}]},
            {"name": "Be good company (social 65)", "any_of": [{"social": {"min": 65}}]},
            {
                "name": "Be loved by the neighbours or the council, or win the election",
                "any_of": [
                    {"rep": {"neighbours": {"min": 6}}},
                    {"rep": {"council": {"min": 6}}},
                    {"flags": ["elected_councillor"]},
                ],
            },
        ],
    },
    "weird": {
        "emoji": "🗝️",
        "name": "Get to the bottom of this town",
        "crossroads": "ambition_weird_crossroads",
        "steps": [
            {
                "name": "Get to know somebody who can't be explained",
                "any_of": [
                    {"cast": {role: "met"}}
                    for role in ("clown", "tree", "witch", "dragon", "alien", "vampire")
                ],
            },
            {
                "name": "Win over the frogs, the appliances, the cult or Grizelda",
                "any_of": [
                    {"rep": {faction: {"min": 4}}}
                    for faction in ("frogs", "appliances", "cult", "goddess")
                ],
            },
            {
                "name": "Bring something odd home",
                "any_of": [
                    {"flags": [flag]} for flag in ("goose_lodger", "pet_toaster", "demon_haunting")
                ]
                + [{"artefacts": {"min": 1}}],
            },
            {
                "name": "Be changed by it: a mutation, a new form or another world",
                "any_of": [
                    {"mutations": {"min": 1}},
                    {"form": ["werewolf", "vampire", "frog", "zombie", "miniature"]},
                    {
                        "place": [
                            "flumpania",
                            "lintwold",
                            "galactic_services",
                            "toadstool_dream",
                            "year_1987",
                            "goose_court",
                            "sub_basement",
                        ]
                    },
                    *(
                        {"flags": [f"was_{form}"]}
                        for form in ("werewolf", "vampire", "frog", "zombie", "miniature")
                    ),
                ],
            },
        ],
    },
    "adventure": {
        "emoji": "🧭",
        "name": "Have a great adventure",
        "crossroads": "ambition_adventure_crossroads",
        "steps": [
            {"name": "Learn to drive", "any_of": [{"experiences": ["driving"]}]},
            {
                "name": "Be fit enough for anything (fitness 65)",
                "any_of": [{"fitness": {"min": 65}}],
            },
            {
                "name": "Live somewhere of your own choosing",
                "any_of": [{"living": ["shared", "own_place"]}],
            },
            {
                "name": "See somewhere else: a year abroad, another world or a bucket list dream",
                "any_of": [
                    {"experiences": ["travelled"]},
                    {"experiences": ["saucer_pilot"]},
                    {
                        "place": [
                            "flumpania",
                            "lintwold",
                            "galactic_services",
                            "thimbledown",
                            "year_1987",
                            "goose_court",
                            "endless_cruise",
                        ]
                    },
                    *(
                        {"flags": [f"bucket_{dream}"]}
                        for dream in ("voyage", "summit", "skydive", "road_trip", "moon")
                    ),
                ],
            },
        ],
    },
}
