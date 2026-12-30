# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_big_update [gadgets/big_update.py]: learn_the_new_layout on a win (in 2 to 8 days)
# --- End of story links ---

# Follows tech_big_update, when "learn_the_new_layout" went well.

EVENT = {
    "id": "after_tech_big_update_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_big_update",
        "option": "learn_the_new_layout",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Another Update",
    "description": "You tamed your phone's new layout, buttons, hamburger clock and all. This morning a message says another update is ready: it will **put everything somewhere else again**.",
    "options": [
        {
            "label": "Install it at once",
            "description": "You've done it before.",
            "critical_success": "You've learnt it before the kettle boils, and it turns out the new torch is magnificent.",
            "success": "A quick tour and you're back in charge.",
            "mild_success": "You find your way, slowly.",
            "mild_failure": "The camera now only takes pictures of your chin.",
            "failure": "It wipes your alarm and you miss a whole morning.",
            "critical_failure": "It restarts for two days and you have to pay someone to wake it.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Press Remind Me Later",
            "description": "For ever, if need be.",
            "critical_success": "You press it so skilfully that the phone gives up and lets you keep things as they are.",
            "success": "Another peaceful week.",
            "mild_success": "It asks twice a day.",
            "mild_failure": "It asks mid-call.",
            "failure": "It installs while you're using the map.",
            "critical_failure": "It updates at midnight out of spite, and speaks only in symbols.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Go without for a bit",
            "description": "Put it in a drawer and look up.",
            "critical_success": "You see a heron, chat to three people and find a banknote on the pavement.",
            "success": "A calm, clear-headed few days.",
            "mild_success": "Nice, if you overlook being lost twice.",
            "mild_failure": "You reach for it every four minutes.",
            "failure": "You miss something everyone's talking about.",
            "critical_failure": "You miss a bill reminder and pay a late fee.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
