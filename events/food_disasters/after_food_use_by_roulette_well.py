# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_use_by_roulette [food_disasters/use_by_roulette.py]: cook_with_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows food_use_by_roulette, when "cook_with_it" went well.

EVENT = {
    "id": "after_food_use_by_roulette_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_use_by_roulette",
        "option": "cook_with_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Bring Out Your Dates",
    "description": "Your old yoghurt turned out rather well, and word has spread that you can cook anything. A neighbour is on the doorstep holding a carrier bag of **food that went out of date more than ten years ago**.",
    "options": [
        {
            "label": "Cook them a feast",
            "description": "Rise to the challenge.",
            "critical_success": "The whole street sits down to a banquet and declares you a marvel.",
            "success": "A tasty, slightly mysterious supper for all.",
            "mild_success": "It's edible, which astonishes everyone.",
            "mild_failure": "The neighbour pushes it politely round the plate.",
            "failure": "The tin of peaches fights back.",
            "critical_failure": "Half the street is in bed by nine and they know whose fault it is.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15, "social": "-S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
        {
            "label": "Sort the safe from the scary",
            "description": "Give honest advice, item by item.",
            "critical_success": "You save them a fortune and they insist on paying you for your wisdom.",
            "success": "They're grateful, and you keep a perfectly good jar of honey.",
            "mild_success": "You agree on most of it.",
            "mild_failure": "They argue for every single tin.",
            "failure": "You pass a tin that should not have passed.",
            "critical_failure": "A jar explodes during inspection, all over their best coat, and you pay the cleaning.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Pretend to be out",
            "description": "Lie flat beneath the window.",
            "critical_success": "They leave the bag and, underneath the tins, a fresh cake by mistake.",
            "success": "They give up and you enjoy a quiet afternoon.",
            "mild_success": "They leave, eventually.",
            "mild_failure": "They spot your feet.",
            "failure": "They post a sardine through the letterbox.",
            "critical_failure": "They wait all day and you crawl to the toilet like a soldier in hiding.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "shifty",
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
    ],
}
