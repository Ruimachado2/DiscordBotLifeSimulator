# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_guest_towels [home_life/guest_towels.py]: say_the_good_towel_is_being_washed on a loss (in 2 to 6 days)
# --- End of story links ---

# The child told everyone.

EVENT = {
    "id": "towel_inspection",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "home_guest_towels",
        "option": "say_the_good_towel_is_being_washed",
        "in_days": [2, 6],
        "outcome": "loss",
    },
    "title": "Cupboard Inspection",
    "description": "People have heard about your lie about the towel. **Auntie Dot**, who is nobody's auntie, has arrived to inspect your airing cupboard for other secrets.",
    "options": [
        {
            "label": "Open it proudly",
            "description": "Nothing to hide.",
            "critical_success": "She finds a forgotten envelope of money behind the sheets and insists you keep it.",
            "success": "She approves of your folding.",
            "mild_success": "She approves of most of it.",
            "mild_failure": "She finds the odd socks.",
            "failure": "She finds something you'd forgotten hiding.",
            "critical_failure": "It all falls on her, and she sues for one cake.",
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Hand her the Good Towel",
            "description": "A bribe.",
            "critical_success": "She's overcome, and leaves you her holiday fund as a swap.",
            "success": "She goes quietly.",
            "mild_success": "She goes, after tea.",
            "mild_failure": "She asks for a second.",
            "failure": "She says bribery is worse than lying.",
            "critical_failure": "She wears it round the town telling people.",
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M"},
            "effects": {"social": "+S"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
        },
        {
            "label": "Stand in front of the door",
            "description": "Nobody gets past.",
            "critical_success": "She's so impressed by your spirit that she takes you to lunch and leaves lots of money under your plate.",
            "success": "She gives up.",
            "mild_success": "She gives up at teatime.",
            "mild_failure": "She gets past on the left.",
            "failure": "She sends in the ferret.",
            "critical_failure": "The door comes off.",
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
