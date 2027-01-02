# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   mus_note_under_door [museum/note_under_door.py]: knock_first on high success (in 3 to 9 days)
# --- End of story links ---

# The Door Behind the Dresser

EVENT = {
    "id": "mus_secret_room",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Door Behind the Dresser",
    "description": "While moving a big old kitchen cupboard for the spring clean, you find a small door behind it. The museum plans show nothing there. The door has a very shiny handle.",
    "options": [
        {
            "label": "Open it",
            "description": "Just a peek.",
            "critical_success": "A whole room of old sweets from the 1950s in perfect condition, and an old record book with good news for you. You are praised as the finder.",
            "success": "A forgotten store of lovely old toys. The curator dances.",
            "mild_success": "A cupboard of mops, but very old mops.",
            "mild_failure": "Behind it is another door, smaller and locked.",
            "failure": "A great grey cloud of moths pours out and into your jumper.",
            "critical_failure": "The door opens onto the museum foyer, from a side that doesn't exist. You don't feel right for a week.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "difficulty": "hard",
            "failure_effects": {
                "stress": 20,
            },
            "critical_success_sets": {
                "personality": {
                    "curious": "+1",
                },
            },
            "text_variants": [
                {
                    "conditions": {"flags": ["manor_settled"]},
                    "success": "After Mallowmere you know a secret door when you see one. Behind it, a store of lovely old toys.",
                    "failure": "You've opened a haunted bookcase without this much trouble. Moths pour into your jumper.",
                }
            ],
        },
        {
            "label": "Knock first",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_note_under_door",
                                "option": "slide_some_sugar_under",
                                "outcome": "mild_success",
                            }
                        ]
                    },
                    "success": "Someone knocks back and slides out your sugar spoon, washed. You're on good terms.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_note_under_door",
                                "option": "slide_some_sugar_under",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Someone knocks back and slides out one sugar lump, on a saucer. You're on good terms.",
                    "mild_failure": "Someone says 'no sugar, not today' and you take it personally.",
                },
            ],
            "description": "Manners cost nothing.",
            "critical_success": "Someone knocks back twice and slides out a very old toffee tin full of coins.",
            "success": "Someone knocks back. You agree to leave each other be.",
            "mild_success": "A faint cough, then nothing.",
            "mild_failure": "Someone says 'not today' and you take it personally.",
            "failure": "The knocking carries on all afternoon from your side.",
            "critical_failure": "The knocking follows you home and does the letterbox.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Push the cupboard back",
            "key": "push_the_dresser_back",
            "description": "Never saw it.",
            "critical_success": "The curator is grateful beyond words. 'You're one of us now,' she says, and gives you cake.",
            "success": "The cupboard goes back and so does your peace of mind.",
            "mild_success": "It goes back, slightly crooked.",
            "mild_failure": "A plate slides off the cupboard.",
            "failure": "The whole top shelf of blue and white plates falls. You have to pay for new ones.",
            "critical_failure": "The cupboard traps your foot, and the little door opens by itself to watch.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
            },
            "money_lost": {
                "mild_failure": "-XS",
                "failure": "-S",
            },
            "failure_effects": {
                "health": -15,
            },
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "mus_note_under_door"}]},
                    "success": "The cupboard goes back. Somebody behind it knocks goodnight.",
                    "mild_success": "It goes back, slightly crooked, so notes can still get out.",
                }
            ],
        },
    ],
}
