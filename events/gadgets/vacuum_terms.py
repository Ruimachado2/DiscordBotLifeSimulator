# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_vacuum_waiting_list [gadgets/vacuum_waiting_list.py]: start_a_little_business on a win (in 5 to 14 days)
# --- End of story links ---

# Follows setting the robot vacuum up in business.

EVENT = {
    "id": "tech_vacuum_terms",
    "stages": ["adult", "senior"],
    "title": "The Vacuum's Terms",
    "description": "After its first week of going round the houses, the robot vacuum has parked across the hall. It has a list of demands, typed on the back of your customers' list.",
    "after": {
        "event": "tech_vacuum_waiting_list",
        "option": "start_a_little_business",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "once": True,
    "options": [
        {
            "label": "Negotiate",
            "description": "It drives a hard bargain.",
            "critical_success": "You agree on Sundays off and a new brush, and it works so hard that the tips pour in.",
            "success": "A fair deal. It shakes on it with a side brush.",
            "mild_success": "You agree to everything but a driver.",
            "mild_failure": "It goes through rule one for two hours.",
            "failure": "You somehow end up working for it.",
            "critical_failure": "The talks fail and it empties its bag on the table.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Read the small writing",
            "key": "read_the_small_print",
            "description": "All forty lines of it.",
            "critical_success": "Line thirty-nine says it will do your house for nothing, for ever.",
            "success": "You spot a line about your biscuits and cross it out.",
            "mild_success": "You understand about half.",
            "mild_failure": "You sign line twelve by accident.",
            "failure": "It's mostly about skirting boards and you lose the thread.",
            "critical_failure": "You've agreed to replace every rug on the round, starting with one.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": -140},
        },
        {
            "label": "Give it a week off",
            "description": "Everyone needs a holiday.",
            "critical_success": "It comes back refreshed, with a postcard it drew of your landing.",
            "success": "It dozes under the sofa, content.",
            "mild_success": "It takes two days and gets bored.",
            "mild_failure": "The customers keep knocking.",
            "failure": "It takes the holiday next door.",
            "critical_failure": "It won't come back until you beg, in front of the street.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
