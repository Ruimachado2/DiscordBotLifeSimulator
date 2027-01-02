# A bake-off feud between number 14 and the nosy neighbour, with the
# character in the middle.

# Not while the aliens may be holding her (events/street_war/war_hostage.py).
NOT_IN_ORBIT = [{"event": "war_hostage", "within_days": 3}]

EVENT = {
    "id": "cast_baker_feud",
    "faction": "neighbours",
    "title": "Flour at Dawn",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 2,
    "conditions": {
        "cast": {"baker": "met", "neighbour": "met"},
        "not_happened": NOT_IN_ORBIT,
    },
    "description": "{baker} and {neighbour} have both entered the same lemon drizzle in the street bake-off. Each says the other stole it. {neighbour} has binoculars and notes. {baker} has a rolling pin.\n\nBoth of them look at you.",
    "options": [
        {
            "label": "Back {baker}",
            "description": "She does have the rolling pin.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_baker_borrowing",
                                "outcome": "win",
                                "option": "offer_to_help_bake_it",
                            },
                        ],
                    },
                    "success": "You've baked beside her and you know her drizzle anywhere. {baker} takes the rosette and saves you the corner piece.",
                    "failure": "You say you'd know her baking anywhere, then praise the wrong one. After that sponge you did together!",
                },
            ],
            "critical_success": "You produce a flour-covered recipe card dated years back. {baker} wins outright and names a bun after you.",
            "success": "{baker} takes the rosette and saves you the corner piece.",
            "mild_success": "{baker} wins, but has to share first place, and says sharing is a kind of winning.",
            "mild_failure": "Your speech in her defence accidentally praises {neighbour}'s icing.",
            "failure": "{baker} loses, and feels you could have shouted more.",
            "critical_failure": "You sit on the drizzle. Her drizzle.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"baker": "+2", "neighbour": "-1"}},
            "failure_sets": {"cast": {"baker": "-1", "neighbour": "-1"}},
        },
        {
            "label": "Back {neighbour}",
            "description": "He has written it all down.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_neighbour_telescope",
                                "outcome": "win",
                                "option": "keep_a_faithful_log",
                            },
                        ],
                    },
                    "success": "You've kept his notebook and you know how careful he is. {neighbour} takes the rosette and records your loyalty.",
                    "failure": "His notes turn out to be about bins. You of all people should know that he mostly writes about bins.",
                },
            ],
            "critical_success": "The notes are flawless. {neighbour} wins and is so moved he lowers the binoculars for a whole afternoon.",
            "success": "{neighbour} takes the rosette and records your loyalty, with the time.",
            "mild_success": "{neighbour} wins because of a tiny rule and reads it out twice.",
            "mild_failure": "His notes turn out to be about bins. You've already vouched for them.",
            "failure": "{neighbour} loses and says it's because of your tone of voice.",
            "critical_failure": "The notes show he copied the recipe over the fence, and you're standing next to him when people find out.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "sets": {"cast": {"neighbour": "+2", "baker": "-2"}},
            "failure_sets": {"cast": {"neighbour": "-1", "baker": "-2"}},
        },
        {
            "label": "Judge it blind",
            "description": "Scientifically. With two forks.",
            "critical_success": "You declare them the same cake and prove it came from a magazine. They're so shocked that they unite against the magazine.",
            "success": "You award a draw with such authority that both accept it.",
            "mild_success": "You call it a draw. Both accept it and neither means it.",
            "mild_failure": "You can't tell them apart and have to keep eating until you feel unwell.",
            "failure": "You pick one, then find you'd muddled the plates. Neither forgives you.",
            "critical_failure": "You say they're both a bit dry. Nobody on the street has ever said such a thing and been forgiven.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": 20, "health": "-XS"},
            "sets": {"cast": {"baker": "+1", "neighbour": "+1"}},
            "failure_sets": {"cast": {"baker": "-1", "neighbour": "-1"}},
        },
        {
            "label": "Enter a shop cake and run",
            "description": "Three lemon drizzles. Chaos.",
            "critical_success": "The shop cake wins. {baker} and {neighbour} are so outraged that they make up on the spot to complain together.",
            "success": "The judges are baffled, the feud is forgotten and you keep the rosette.",
            "mild_success": "Your cake places third. It's enough to distract everyone for an hour.",
            "mild_failure": "The price label is still on the bottom.",
            "failure": "{baker} knows a shop sponge at twenty paces and says so.",
            "critical_failure": "Both of them turn on you. It's the only thing they have ever agreed about.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": 15},
            "money_lost": {"mild_failure": "-XS"},
            "failure_sets": {"cast": {"baker": "-1", "neighbour": "-1"}},
        },
    ],
}
