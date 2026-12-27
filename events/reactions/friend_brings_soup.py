# The best friend turns up when the character gets depressed.

EVENT = {
    "id": "reaction_friend_brings_soup",
    "reaction": "depressed",
    "followup_only": True,
    "conditions": {"flags": ["best_friend"]},
    "title": "{friend} Brings Soup",
    "description": (
        "There's a knock at the door. It's {friend}, holding a pan of soup with both hands "
        "and a box of board games under one arm.\n\n"
        "'You've not answered a message in a week,' they say. 'So I'm coming in.'"
    ),
    "options": [
        {
            "label": "Let them in",
            "description": "Soup and company. That's all.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_cook_rough_day",
                                "outcome": "win",
                                "option": "ask_her_to_stay",
                            },
                        ],
                    },
                    "success": "You've already learnt from a dinner lady that it's all right to ask someone to stay. You do, and feel looked after.",
                },
            ],
            "critical_success": "You eat soup, play a terrible board game and laugh until you cry, then just cry a bit. {friend} stays until midnight. It's the best evening in ages.",
            "success": "The soup is good and {friend} doesn't ask hard questions. You feel looked after.",
            "mild_success": "You don't say much, but {friend} doesn't mind. Having someone there helps.",
            "mild_failure": "You let them in but can't really talk. {friend} leaves the soup and a hug.",
            "failure": "You feel too awful to be good company. {friend} goes, worried.",
            "critical_failure": "You snap at {friend} for 'checking up on you'. They leave the soup on the step. It's cold by morning.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"gloom": "-3"},
        },
        {
            "label": "Go for a walk together",
            "description": "Outside. In the actual air.",
            "critical_success": "You walk for miles and talk about everything. You get home with muddy shoes and a clear head.",
            "success": "A long walk with {friend}. The world looks a little less grey by the end of it.",
            "mild_success": "Twenty minutes round the park. It counts.",
            "mild_failure": "You manage to the end of the road and have to turn back.",
            "failure": "The walk feels endless and you spend it apologising.",
            "critical_failure": "It pours down. You both get soaked and you feel like even the weather is out to get you.",
            "checks": {"health": 1},
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"gloom": "-2"},
        },
        {
            "label": "Pretend to be asleep",
            "description": "They'll go away. Probably.",
            "critical_success": "{friend} leaves the soup and a funny note on the doorstep. Reading it makes you smile for real.",
            "success": "{friend} goes, but texts you something kind. You reply, which is a start.",
            "mild_success": "{friend} leaves the soup. The soup is very good.",
            "mild_failure": "{friend} knocks for ages. You lie there feeling guilty.",
            "failure": "{friend} climbs in through the window. Now it's awkward and you're still in your pyjamas.",
            "critical_failure": "{friend} calls the police for a welfare check. Two officers watch you eat soup in your dressing gown.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}
