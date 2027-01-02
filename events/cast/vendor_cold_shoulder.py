# A slighted Mr Frost brings the weather with him.

EVENT = {
    "id": "cast_vendor_cold_shoulder",
    "title": "Your Own Personal Sleet",
    "conditions": {"cast": {"vendor": {"max": -2}}},
    "weight": 2,
    "description": "It's a fine day everywhere except over you, where icy rain is falling. The ice cream van drives slowly behind you, as slow as you walk. {vendor} doesn't look at you. He just polishes an ice cream scoop.",
    "options": [
        {
            "label": "Apologise at the hatch",
            "description": "Swallow your pride, and some sleet.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_vendor_arrives",
                                "outcome": "win",
                                "option": "take_him_out_a_hot_drink",
                            },
                        ],
                    },
                    "success": "He looks at you for a long while. 'You brought me something warm once,' he says, and the sleet stops.",
                    "failure": "You remind him about the warm mug. 'That was then,' he says, and the sleet turns to hail.",
                },
            ],
            "critical_success": "{vendor} thaws completely, hands you a flavour called 'All Forgiven' and the sun comes out on the spot.",
            "success": "He accepts with dignity and the sleet stops.",
            "mild_success": "The sleet eases to a drizzle. It's a start.",
            "mild_failure": "He says 'Sorry, we're closed' through the open hatch.",
            "failure": "You say sorry for the wrong thing. The sleet turns to hail.",
            "critical_failure": "You sneeze all over the sprinkles halfway through. It snows on you till bedtime.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "sets": {"cast": {"vendor": "+3"}},
            "failure_sets": {"cast": {"vendor": "-1"}},
        },
        {
            "label": "Buy the dearest thing on the board",
            "description": "Money talks, even to ice cream men.",
            "critical_success": "It's a tower of a sundae that tastes of your best day ever. {vendor} is all smiles again.",
            "success": "He builds it with great care and visibly cheers up.",
            "mild_success": "He serves it coolly, but he serves it.",
            "mild_failure": "He takes the money and hands you a single wafer.",
            "failure": "The sundae tastes of regret, and he meant it to.",
            "critical_failure": "It topples down your front and freezes there. He doesn't offer a napkin.",
            "checks": {"happiness": 1},
            "effects": {"money": "-S", "happiness": "+M"},
            "sets": {"cast": {"vendor": "+2"}},
            "failure_sets": {"cast": {"vendor": "-1"}},
        },
        {
            "label": "Put up with it",
            "description": "It's only weather.",
            "critical_success": "You whistle through the sleet so cheerfully that he gives up and offers a truce.",
            "success": "You dig out a big coat and carry on. It's quite bracing.",
            "mild_success": "You get by, a bit damp.",
            "mild_failure": "Your socks give in first.",
            "failure": "You catch a stinking cold while he watches.",
            "critical_failure": "The sleet follows you indoors and ruins the carpet.",
            "checks": {"health": 1},
            "effects": {"fitness": "+S"},
            "failure_effects": {"health": "-M"},
            "critical_success_sets": {"cast": {"vendor": "+2"}},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Let his tyres down",
            "description": "Petty. Very petty.",
            "critical_success": "While you're crouched there you find his lost scoop. He's so grateful that he never notices the valve in your hand, and calls it quits.",
            "success": "The van can't follow. The sun finds you again.",
            "mild_success": "One tyre goes flat. The sleet lags a street behind.",
            "mild_failure": "He leans out and watches you the whole time.",
            "failure": "He has a spare, a very long memory and more sleet.",
            "critical_failure": "He catches you at it. Your shoes fill with slush, and you pay for the valve.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "money_lost": {"critical_failure": "-S"},
            "critical_success_sets": {"cast": {"vendor": "+3"}},
            "failure_sets": {"cast": {"vendor": "-1"}},
        },
        {
            "label": "Hand him the forever-warm pebble to hold",
            "description": "Just for a minute. You want it back.",
            "conditions": {
                "flags": [
                    "forever_warm_pebble",
                ],
            },
            "critical_success": "He holds it, shuts his eyes and remembers a summer. When he hands it back he's smiling, and there are coins frozen to it.",
            "success": "He warms his hands properly for the first time in years. The sleet gives up.",
            "mild_success": "He holds it at arm's length, but the sleet slows.",
            "mild_failure": "He says it's melting his stock, and hands it straight back.",
            "failure": "His whole freezer begins to drip. He is not grateful.",
            "critical_failure": "The ice cream turns to soup and he drives off in a blizzard of his own making, straight over your shoes.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "sets": {
                "cast": {
                    "vendor": "+3",
                },
            },
            "failure_sets": {
                "cast": {
                    "vendor": "-1",
                },
            },
            "critical_failure_effects": {"happiness": -20},
        },
    ],
}
