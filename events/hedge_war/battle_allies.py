# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   battle_declaration [hedge_war/battle_declaration.py]: any option (next day)
# Always books:
#   battle_arsenal [hedge_war/battle_arsenal.py]: any option (next day), if its conditions hold
# --- End of story links ---

# The War of the Wheelie Bins, part three: picking allies. A success
# sets battle_ally_*, which opens options later.

EVENT = {
    "id": "battle_allies",
    "title": "Who's With You?",
    "description": "The Residents' Emergency Committee has thirty members, a tea rota and a map with your house circled in red. You have a kettle.\n\nYou need friends. Doreen at number 14 thinks Mr Pemberton's too fussy. Big Sue owns a van full of tools. Maurice is free most days, on account of being a magician.",
    "faction": "neighbours",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "conditions": {
        "form": "human",
    },
    "after": [
        {
            "event": "battle_declaration",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Call on Doreen",
            "description": "Bring milk. She'll ask.",
            "critical_success": "She takes off her apron, which nobody has ever seen her do. You have a general.",
            "success": "She's in before you've finished asking. She's had a list of complaints ready since spring.",
            "mild_success": "She's in. 'Only because he's so annoying,' she says, and puts the kettle on.",
            "mild_failure": "She'll think about it, which means no, with a biscuit.",
            "failure": "You bring the wrong milk. There are standards.",
            "critical_failure": "You call him 'that silly man' once too often. Only she's allowed to say that. The door shuts.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "battle_ally_doreen",
                ],
                "cast": {
                    "baker": "+1",
                },
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "street_romance",
                        ],
                    },
                    "success": "She's in, pie on Thursdays or not. 'He can have his pie,' she says, 'and he can have a war.'",
                },
            ],
        },
        {
            "label": "Hire Big Sue",
            "description": "Cheap price for friends.",
            "critical_success": "Sue's in, free of charge, and she's brought drawings. Some of them are very large.",
            "success": "Sue's in. 'I've always wanted to build something that throws things.'",
            "mild_success": "Sue's in, evenings only. She's already eyeing your wheelbarrow.",
            "mild_failure": "'I might be free in June,' says Sue, and takes a custard cream for coming round.",
            "failure": "Sue's booked up. By him. She's very sorry about it.",
            "critical_failure": "Sue mends your gate while she listens. It now only opens for Mr Pemberton.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "battle_ally_sue",
                ],
                "cast": {
                    "fixer": "+1",
                },
            },
        },
        {
            "label": "Enlist Maurice",
            "description": "He says he can make things vanish.",
            "critical_success": "Maurice makes Mr Pemberton's hat vanish from across the road. Neither of them knows how. He's in.",
            "success": "Maurice is in, and one of his smoke puffs actually works. That will be useful in a war.",
            "mild_success": "Maurice is in. He's brought a cape and enough seed for lots of pigeons, but no pigeons.",
            "mild_failure": "Maurice says he's in, then vanishes. By bus.",
            "failure": "Maurice pulls out a string of hankies, can't find the end and has to leave with them.",
            "critical_failure": "Maurice makes your front door vanish, and only your front door. He goes home to read up on it.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "battle_ally_maurice",
                ],
                "cast": {
                    "magician": "+1",
                },
            },
        },
        {
            "label": "Stand alone",
            "description": "One against the street. It sounds good.",
            "critical_success": "A lone figure at the window, unafraid. Somebody at number 3 starts to find it rather stirring.",
            "success": "You write a rota with only your name on it, and stick to it. You feel tremendous.",
            "mild_success": "It's quiet on your side. At least nobody argues about tactics.",
            "mild_failure": "You feel very noble for about an hour.",
            "failure": "Alone turns out to mean making all your own sandwiches. You forget to.",
            "critical_failure": "You give a speech on the step about standing alone, and lock yourself out halfway through.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+S",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
                "social": "-XS",
            },
        },
    ],
}
