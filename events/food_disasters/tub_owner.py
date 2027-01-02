# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_freezer_mystery_tub [food_disasters/freezer_mystery_tub.py]: defrost_it_and_find_out on a win (in 2 to 6 days)
# May book:
#   tub_supper [food_disasters/tub_supper.py]: cook on a win (in 4 to 10 days)
# --- End of story links ---

# Somebody wants their tub back.

EVENT = {
    "id": "tub_owner",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "food_freezer_mystery_tub",
        "option": "defrost_it_and_find_out",
        "in_days": [2, 6],
        "outcome": "win",
    },
    "title": "About My Tub",
    "description": "**Mrs Bellweather** from over the road is at the door. The tub you defrosted was hers. She left it with you to keep it safe, and now she'd like it back. With the food in it.",
    "options": [
        {
            "label": "Cook a replacement",
            "description": "From memory.",
            "critical_success": "It's better than hers. She cries, and gives you the family recipe tin with the savings in the lid.",
            "success": "She says it's very close.",
            "mild_success": "She says it'll do.",
            "mild_failure": "She says it won't.",
            "failure": "She's ill, and says so loudly.",
            "critical_failure": "Your kitchen catches light and she watches.",
            "key": "cook",
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"success": {"neighbours": "+1"}},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Confess you ate it",
            "description": "All of it.",
            "critical_success": "She's so moved that anyone liked it that she pays you to eat the rest of her freezer.",
            "success": "She forgives you.",
            "mild_success": "She forgives you, slowly.",
            "mild_failure": "She wants the tub washed twice.",
            "failure": "She tells the street.",
            "critical_failure": "She hands you a bill going back years.",
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-2"}},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Say there was no tub",
            "description": "Look puzzled.",
            "critical_success": "She decides it must be at the church, finds money there instead and splits it with you.",
            "success": "She believes you.",
            "mild_success": "She half believes you.",
            "mild_failure": "She spots the tub on your draining board.",
            "failure": "She searches your freezer.",
            "critical_failure": "She builds a tub detector.",
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-2"}},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
