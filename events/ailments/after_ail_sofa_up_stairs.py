# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ail_sofa_up_stairs [ailments/sofa_up_stairs.py]: direct_from_the_top on a win (in 2 to 8 days)
# May book:
#   then_ail_sofa_up_stairs [ailments/then_ail_sofa_up_stairs.py]: direct_the_piano on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows ail_sofa_up_stairs, when "direct_from_the_top" went well.

EVENT = {
    "id": "after_ail_sofa_up_stairs",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ail_sofa_up_stairs",
        "option": "direct_from_the_top",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Sofa Director",
    "description": "Since you **steered that enormous sofa up the stairs**, you have a reputation. A man you've never met is on the pavement with a piano, a narrow front door and a pleading face.",
    "options": [
        {
            "label": "Direct the piano",
            "description": "Point confidently and say 'turn it'",
            "critical_success": "It glides in without touching a thing. He plays you a tune of thanks and the street joins in.",
            "success": "The piano goes in, easy as you like. He gives you a little money for your trouble.",
            "mild_success": "It gets in, a few notes flatter than before.",
            "mild_failure": "The piano wedges in the doorway and stays there for lunch.",
            "failure": "It rolls backwards down the path while you're still saying 'left'.",
            "critical_failure": "The piano and the door frame become one object, with your foot under it.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "money_gained": {"critical_success": "+S", "success": "+S"},
        },
        {
            "label": "Suggest the window",
            "description": "A bolder route",
            "critical_success": "The window comes out, the piano swings in and passers-by applaud your vision.",
            "success": "It's a clever idea and it works with an inch to spare.",
            "mild_success": "It goes in, though the curtains come with it.",
            "mild_failure": "The window is smaller than the door. You did not measure.",
            "failure": "The rope slips and the piano sits in the hedge all afternoon.",
            "critical_failure": "The window frame cracks and everybody looks at whoever said 'window'. That was you.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Announce your retirement",
            "description": "Leave on a high",
            "critical_success": "He respects your choice so much that he only asks you to wish him luck. That is enough, and the piano goes in.",
            "success": "He thanks you anyway and gets some young men to help.",
            "mild_success": "He accepts it, after one last question about angles.",
            "mild_failure": "He stands there looking at you until you feel dreadful.",
            "failure": "He tries alone and you're called back to free him.",
            "critical_failure": "The piano gets away from him and blocks your gate for two days.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
