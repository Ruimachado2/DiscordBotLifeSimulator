# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   life_waiting_list [life_admin/waiting_list.py]: any option (in 3 days)
# --- End of story links ---

# Part two: the day itself.

EVENT = {
    "id": "life_operation_day",
    "followup_only": True,
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "No Breakfast Today",
    "description": "It's operation day. You're in a gown that doesn't shut, and someone has drawn an arrow on your knee.",
    "options": [
        {
            "label": "Be brave and quiet",
            "description": "Count backwards.",
            "critical_success": "You're up and dancing by teatime.",
            "success": "A quick recovery.",
            "mild_success": "It's done. Toast has never tasted better.",
            "mild_failure": "It's done, though you limp for a while.",
            "failure": "You wake up sore, sick and without your socks.",
            "critical_failure": "You wake up halfway and give directions.",
            "effects": {
                "health": "+L",
            },
            "failure_effects": {
                "health": -20,
            },
            "checks": {
                "health": 1,
            },
            "critical_failure_effects": {"stress": 30},
        },
        {
            "label": "Chat to the surgeon",
            "description": "Make a friend.",
            "critical_success": "They take out an old splinter for free.",
            "success": "They take extra care over you.",
            "mild_success": "A nice chat, a decent job.",
            "mild_failure": "They put you to sleep in the middle of a sentence.",
            "failure": "They ask for a different patient.",
            "critical_failure": "You distract them so badly they do your other knee.",
            "effects": {
                "social": "+S",
                "health": "+M",
            },
            "failure_effects": {
                "health": -15,
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Lose your nerve and go home",
            "description": "In the gown.",
            "critical_success": "The sprint for the door cures you.",
            "success": "A quick walk home and your knee clicks back into place.",
            "mild_success": "You go home. The knee isn't so bad.",
            "mild_failure": "You go home and feel foolish.",
            "failure": "You get home, and the knee gets worse.",
            "critical_failure": "You're caught on the bus, and the gown is still open.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -20,
                "happiness": "-S",
            },
            "difficulty": "hard",
        },
    ],
}
