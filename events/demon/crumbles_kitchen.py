# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_demon_crumbles_kitchen [demon/after_demon_crumbles_kitchen.py]: negotiate_a_rota on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Crumbles won't have Pib in the kitchen.

EVENT = {
    "id": "demon_crumbles_kitchen",
    "title": "Not in My Kitchen",
    "description": "Crumbles has wedged itself in the kitchen doorway with its lever down. Pib stands in the hall, holding a fork in a suggestive manner.",
    "weight": 3,
    "conditions": {
        "flags": ["demon_haunting", "pet_toaster"],
    },
    "options": [
        {
            "label": "Back the toaster",
            "description": "It was here first.",
            "critical_failure": "Pib turns Crumbles into a sandwich press for the afternoon.",
            "failure": "Both of them sulk at you.",
            "mild_failure": "Toast flies for an hour.",
            "mild_success": "Pib retreats to the airing cupboard.",
            "success": "Crumbles sees him off with a volley of crusts.",
            "critical_success": "Pib surrenders formally, and the kitchen is safe all week.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "rep": {
                    "appliances": "+1",
                },
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Negotiate a rota",
            "description": "Kitchen on alternate hours.",
            "critical_failure": "They both claim breakfast and it gets physical.",
            "failure": "Pib forges the rota.",
            "mild_failure": "Nobody reads it.",
            "mild_success": "It holds until teatime.",
            "success": "An uneasy peace with excellent toast.",
            "critical_success": "They become a double act. Breakfast has never been better.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "health": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
