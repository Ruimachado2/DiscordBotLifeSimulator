# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   house_roof [house/house_roof.py]: any option on a loss (in 2 days)
# --- End of story links ---

# The roofer, a couple of days into the leak.

EVENT = {
    "id": "house_roof_builder",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "home_owner",
            "disaster_roof",
        ],
    },
    "followup_only": True,
    "title": "The Roofer Returns",
    "description": "A roofer stands in your front garden, shaking his head slowly. 'I wouldn't have started from here,' he says.",
    "options": [
        {
            "label": "A whole new roof",
            "description": "Once and for all.",
            "critical_success": "A fine new roof, and he sells the old tiles for you.",
            "success": "A fine new roof.",
            "mild_success": "A new roof, mostly the right colour.",
            "mild_failure": "The scaffolding goes up. Nothing else does.",
            "failure": "He runs out of tiles halfway across.",
            "critical_failure": "He takes the old roof off, then it rains for nine days.",
            "effects": {
                "money": "-L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+L",
            },
            "sets": {
                "flags": [
                    "-disaster_roof",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_roof",
                ],
            },
        },
        {
            "label": "Patch it",
            "description": "A dab of something black.",
            "critical_success": "The patch is better than the rest of the roof.",
            "success": "A cheap, tidy fix that works.",
            "mild_success": "It holds, if you don't look at it.",
            "mild_failure": "It stops one leak and reveals another.",
            "failure": "The patch holds for one whole shower.",
            "critical_failure": "The patch catches the wind like a sail and takes the chimney pot.",
            "effects": {
                "money": "-S",
            },
            "difficulty": "hard",
            "money_lost": {
                "critical_failure": "-M",
            },
            "sets": {
                "flags": [
                    "-disaster_roof",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_roof",
                ],
            },
        },
        {
            "label": "Ask Big Sue",
            "description": "She mends everything.",
            "critical_success": "Fixed so well that birds come to admire it.",
            "success": "Fixed, for a slice of cake.",
            "mild_success": "Fixed. It now opens in summer.",
            "mild_failure": "She fixes the gutter and calls it progress.",
            "failure": "'Roofs aren't my day,' says Big Sue.",
            "critical_failure": "Big Sue fixes it with a garden shed. The neighbours get up a petition.",
            "effects": {
                "social": "+S",
            },
            "conditions": {
                "cast": {
                    "fixer": "met",
                },
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "sets": {
                "flags": [
                    "-disaster_roof",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_roof",
                ],
            },
        },
    ],
}
