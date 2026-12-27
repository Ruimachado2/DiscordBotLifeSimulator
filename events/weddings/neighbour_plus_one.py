# A Plus One for Next Door

EVENT = {
    "id": "wed_neighbour_plus_one",
    "faction": "neighbours",
    "stages": ["young_adult", "adult", "senior"],
    "title": "A Plus One for Next Door",
    "description": "{neighbour} has a wedding invitation that says 'plus one', and no intention of wasting a free meal. You're it.",
    "conditions": {"cast": {"neighbour": "met"}},
    "options": [
        {
            "label": "Go and behave",
            "description": "Best manners.",
            "critical_success": "You're both so charming that the couple seat you by the chocolate fountain. {neighbour} is thrilled with you.",
            "success": "A very pleasant day. {neighbour} introduces you to everyone as 'a good one'.",
            "mild_success": "Nice enough, though you hear about hedges for an hour.",
            "mild_failure": "You yawn during the vows and get a sharp nudge.",
            "failure": "You drop off in the service and snore.",
            "critical_failure": "You wake shouting during 'speak now'. {neighbour} pretends not to know you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"neighbour": "+1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "neighbour": {
                                "min": 3,
                            },
                        },
                    },
                    "success": "A very pleasant day. {neighbour} introduces you to everyone as 'practically family'.",
                },
            ],
        },
        {
            "label": "Smuggle food home together",
            "description": "Bring a big bag.",
            "critical_success": "You clear out with a whole ham. {neighbour} has never been prouder of anyone.",
            "success": "Two bulging napkins each and not a soul the wiser.",
            "mild_success": "You get away with some vol-au-vents, slightly squashed.",
            "mild_failure": "The bag splits in the car park.",
            "failure": "The bride's father catches you with a chicken leg in each pocket.",
            "critical_failure": "You're searched at the door, and banned from the hall.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-M"},
            "sets": {"cast": {"neighbour": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_neighbour_plus_one",
                                "option": "smuggle_food_home_together",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You've done this together before and have a system now. Two bulging napkins each and not a soul the wiser.",
                    "failure": "The bride's father has heard about you two. He catches you with a chicken leg in each pocket.",
                },
            ],
        },
        {
            "label": "Make your excuses",
            "description": "A mystery ailment.",
            "critical_success": "Your excuse is so good that {neighbour} brings you cake anyway.",
            "success": "Believed completely. You have a lovely quiet day.",
            "mild_success": "Half believed. There's a long look over the fence.",
            "mild_failure": "{neighbour} sees you in the garden, hopping about in perfect health.",
            "failure": "{neighbour} tells the whole road what you're really like.",
            "critical_failure": "{neighbour} brings the wedding party round to cheer you up.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
            "failure_sets": {"cast": {"neighbour": "-1"}, "rep": {"neighbours": "-1"}},
        },
    ],
}
