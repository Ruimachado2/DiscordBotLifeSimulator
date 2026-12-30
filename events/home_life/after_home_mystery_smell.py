# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_mystery_smell [home_life/mystery_smell.py]: learn_to_live_with_it on a win (in 2 to 8 days)
# May book:
#   then_home_mystery_smell [home_life/then_home_mystery_smell.py]: recreate_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows home_mystery_smell, when "learn_to_live_with_it" went well.

EVENT = {
    "id": "after_home_mystery_smell",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_mystery_smell",
        "option": "learn_to_live_with_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Where Did It Go?",
    "description": "You learned to live with the mystery smell, more or less. This morning, without any warning, **the hallway smells of absolutely nothing**.",
    "options": [
        {
            "label": "Look for it",
            "description": "You ought to check.",
            "critical_success": "You find it has moved to the garden, where the flowers are doing wonders.",
            "success": "You find a faint trace by the door and feel oddly reassured.",
            "mild_success": "No sign, but you enjoy the fresh air.",
            "mild_failure": "You spend the day on your knees sniffing skirting boards.",
            "failure": "You find a different smell, with no manners at all.",
            "critical_failure": "You lift a floorboard to check and can't get it back.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Celebrate with visitors",
            "description": "The hallway is open for business.",
            "critical_success": "Your guests adore the place and the evening goes on until dawn.",
            "success": "A lovely gathering, with no remarks about the air.",
            "mild_success": "A nice evening, though somebody sniffs once.",
            "mild_failure": "You keep asking everyone if they can smell anything.",
            "failure": "A guest's shoes bring in a new one.",
            "critical_failure": "The old smell returns mid-party, directly behind the guest of honour.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Recreate it",
            "description": "The house feels wrong without it.",
            "critical_success": "You get it exactly right and bottle it. A shop in town buys the lot.",
            "success": "A satsuma and an old sock do the trick. Home again.",
            "mild_success": "It's close, but lacks depth.",
            "mild_failure": "You make something far stronger.",
            "failure": "The kitchen is out of use until further notice.",
            "critical_failure": "The neighbours call a meeting about your experiment.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
