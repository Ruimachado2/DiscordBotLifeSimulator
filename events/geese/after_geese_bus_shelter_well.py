# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_bus_shelter [geese/bus_shelter.py]: ask_politely_if_you_may on a win (in 2 to 8 days)
# --- End of story links ---

# Follows geese_bus_shelter, when "ask_politely_if_you_may" went well.

EVENT = {
    "id": "after_geese_bus_shelter_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_bus_shelter",
        "option": "ask_politely_if_you_may",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Turn Under Yours",
    "description": "The geese made room for you in the shelter, and geese never forget a favour. Today it's pouring again, you have an umbrella and **two neat rows of them** are looking at it hopefully.",
    "options": [
        {
            "label": "Hold it over them",
            "description": "Repay the favour and get soaked.",
            "critical_success": "The sun comes out at once, and the geese present you with a feather of high regard and a dropped coin.",
            "success": "They're dry and happy. The favour is repaid.",
            "mild_success": "You shelter half of them. They call it fair.",
            "mild_failure": "You drip for an hour and they find fault with your angle.",
            "failure": "The umbrella blows inside out.",
            "critical_failure": "The wind pushes you and the umbrella right into their rows.",
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "conduct": "kind",
            "money_gained": {"critical_success": "+XS"},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "mild_success": {"geese": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Give them the umbrella",
            "description": "It's theirs now.",
            "critical_success": "They march off beneath it like royalty and later send a far finer one, with a pearl handle.",
            "success": "A generous act, well noted.",
            "mild_success": "They take it without a word.",
            "mild_failure": "They can't agree who holds it.",
            "failure": "They give it back, broken, with a look.",
            "critical_failure": "They think you're mocking their feathers, and you're chased home through the rain.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Offer to share it",
            "description": "One space, goose-sized, for one.",
            "critical_success": "You take it in turns with such good manners that the whole shelter honks in approval.",
            "success": "A goose joins you and you both stay fairly dry.",
            "mild_success": "It takes the dry side.",
            "mild_failure": "The goose takes over the umbrella.",
            "failure": "A second goose pushes in and you're out.",
            "critical_failure": "They all try at once and the umbrella does not survive, nor does your dignity.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"social": 1},
            "standing": {
                "critical_success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-1"},
            },
        },
    ],
}
