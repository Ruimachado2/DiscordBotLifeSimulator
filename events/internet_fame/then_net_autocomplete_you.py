# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_net_autocomplete_you [internet_fame/after_net_autocomplete_you.py]: invite_them_for_a_walk on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_net_autocomplete_you, when "invite_them_for_a_walk" went well.

EVENT = {
    "id": "then_net_autocomplete_you",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_net_autocomplete_you",
        "option": "invite_them_for_a_walk",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Walking Club",
    "description": "You took the man who loves shoes out for a walk and it turned out rather nice. He has come back with friends, all of them **in very good walking shoes**.",
    "options": [
        {
            "label": "Lead them on a long walk",
            "description": "Out past the cliffs",
            "critical_success": "It's a glorious day, everyone glows and they insist on paying you for the finest route of their lives.",
            "success": "A grand walk. Your legs thank you, eventually.",
            "mild_success": "A decent loop, with one blister.",
            "mild_failure": "You get lost behind the allotments.",
            "failure": "It rains hard, and they blame your left shoe.",
            "critical_failure": "You lead them all into a bog, and your shoes never recover.",
            "effects": {"fitness": "+M", "happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Start a proper club",
            "description": "Badges and a list of who brings tea",
            "critical_success": "The club is a sensation, and not one member has mentioned feet in weeks.",
            "success": "A cheerful weekly outing with excellent sandwiches.",
            "mild_success": "A small club, with a long argument about socks.",
            "mild_failure": "You are made to take the minutes.",
            "failure": "The club argues about shoe laces and breaks into two groups.",
            "critical_failure": "They vote your left shoe their mascot, and take it.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Stay in with your feet up",
            "description": "Wave them off from the window",
            "critical_success": "You have a perfect restful day, and they bring back a cream cake for the absent member.",
            "success": "A blissful sit-down.",
            "mild_success": "A nice rest, with some tapping at the glass.",
            "mild_failure": "They wait at the gate until dusk.",
            "failure": "They peer through the letterbox at your slippers.",
            "critical_failure": "They post that you've given up walking, and the internet is concerned.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
        },
    ],
}
