# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   house_roof_builder [house/house_roof_builder.py]: any option on a loss (in 2 days), if its conditions hold
# --- End of story links ---

# The start of the roof problem.

EVENT = {
    "id": "house_roof",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "home_owner",
            "-disaster_roof",
        ],
    },
    "title": "Drip, From Above",
    "description": "A tile has left your roof and is now in the flowerbed. It's raining. You have just felt a drip on your nose, indoors.",
    "options": [
        {
            "label": "Go up a ladder",
            "description": "How hard can a tile be?",
            "critical_success": "Fixed, gutters cleared and a lovely view of the whole street.",
            "success": "Fixed, with only a little wobbling.",
            "mild_success": "The tile goes back on, slightly crooked. It holds.",
            "mild_failure": "The ladder blows over and you sit on the roof until teatime. The hole stays.",
            "failure": "You knock off three more tiles getting to the first.",
            "critical_failure": "You go through the roof, the loft, the bedroom floor and the kitchen table. There is now a you-shaped hole the whole way down.",
            "effects": {
                "fitness": "+S",
            },
            "failure_effects": {
                "health": -15,
            },
            "checks": {
                "fitness": 1,
            },
            "failure_sets": {
                "flags": [
                    "disaster_roof",
                ],
            },
            "failure_followup": {
                "event": "house_roof_builder",
                "in_days": 2,
            },
            "deadly": "Fell through their own roof",
        },
        {
            "label": "Get a roofer in",
            "description": "Three quotes, naturally.",
            "critical_success": "A neat job, and he finds a cricket ball from 1976 worth something.",
            "success": "A neat job, done in a morning.",
            "mild_success": "He fixes it, after finding 'a few other bits'.",
            "mild_failure": "He nails a carrier bag over it.",
            "failure": "He takes a deposit and a photograph, and isn't seen again.",
            "critical_failure": "You pick the cheapest quote, a single button. He takes the button and most of the roof.",
            "effects": {
                "money": "-M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "failure_sets": {
                "flags": [
                    "disaster_roof",
                ],
            },
            "failure_followup": {
                "event": "house_roof_builder",
                "in_days": 2,
            },
        },
        {
            "label": "Put a bucket under it",
            "description": "A classic.",
            "critical_success": "A passing roofer sees the bucket through the window and fixes it for free.",
            "success": "The tile was only loose. It slides back by itself in the next gale.",
            "mild_success": "The rain stops before the bucket fills. Lucky.",
            "mild_failure": "The drip moves to a spot without a bucket.",
            "failure": "You need a second bucket. Then the washing-up bowl.",
            "critical_failure": "The bucket fills, tips over and takes the carpet with it.",
            "effects": {
                "happiness": "+XS",
            },
            "difficulty": "hard",
            "money_lost": {"critical_failure": -140},
            "failure_sets": {
                "flags": [
                    "disaster_roof",
                ],
            },
            "failure_followup": {
                "event": "house_roof_builder",
                "in_days": 2,
            },
        },
    ],
}
