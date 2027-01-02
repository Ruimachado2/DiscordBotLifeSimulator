# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_night_gates [the_park/night_gates.py]: camp_on_the_bandstand on high failure (in 3 to 8 days)
# --- End of story links ---

# Back to the breathing under the bandstand.

EVENT = {
    "id": "park_under_bandstand",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Under the Steps",
    "after": {
        "event": "park_night_gates",
        "option": "camp_on_the_bandstand",
        "outcome": "failure",
        "in_days": [3, 8],
    },
    "description": "You can't stop thinking about your night on the bandstand, and the something breathing under the steps. It's broad daylight now. The little door to the space beneath is ajar.",
    "options": [
        {
            "label": "Go in and look",
            "description": "Take a torch.",
            "critical_success": "It's an old badger with a chest cold and a biscuit tin of lost coins, which he insists you have for asking after him.",
            "success": "It's a hedgehog, snoring very loudly for its size. You sleep much better for knowing.",
            "mild_success": "You hear it, but only see its slippers.",
            "mild_failure": "Something sneezes in your face.",
            "failure": "The door swings shut and you spend the afternoon under there.",
            "critical_failure": "Whatever it is, it takes your torch and tells you to leave.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Leave it a blanket",
            "description": "It sounded cold.",
            "critical_success": "In the morning the blanket is folded on your doorstep, washed, with a shiny button on top.",
            "success": "The breathing turns into contented snoring.",
            "mild_success": "The blanket goes in. Nothing comes out.",
            "mild_failure": "It pushes the blanket back out. Wrong sort.",
            "failure": "It takes the blanket and your coat.",
            "critical_failure": "It follows the smell of the blanket to your house.",
            "effects": {"happiness": "+M"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Tell the park keeper",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "park_keeper_hat", "option": "wade", "outcome": "win"}
                        ]
                    },
                    "success": "For the one who saved his hat, he says he'll see to it at once, and does.",
                    "failure": "Hat or no hat, he asks what you were doing there at night.",
                },
            ],
            "description": "It's his bandstand.",
            "critical_success": "The keeper confesses he's been looking for his uncle for some time, and rewards you handsomely.",
            "success": "He says he'll see to it, and does.",
            "mild_success": "He writes it down under 'breathing, general'.",
            "mild_failure": "He says there is no under the bandstand.",
            "failure": "He asks what you were doing there at night.",
            "critical_failure": "He makes you go in first.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
