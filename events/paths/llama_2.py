# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   path_llama_1 [paths/llama_1.py]: any option (in 5 to 12 days)
# Always books:
#   path_llama_3 [paths/llama_3.py]: any option (in 5 to 12 days), if its conditions hold
# --- End of story links ---

# The llama path, part 2 of 3.

EVENT = {
    "id": "path_llama_2",
    "followup_only": True,
    "once": True,
    "after": {"event": "path_llama_1", "in_days": [5, 12]},
    "conditions": {"flags": ["path_llama"]},
    "title": "The Humble Contest",
    "description": "To move up in the cult you must be **more humble than Sister Ottoline**, who really wants to win at being humble.",
    "options": [
        {
            "label": "Praise her humility",
            "description": "Sincerely.",
            "critical_success": "She's so overcome that she boasts, and loses.",
            "success": "You're judged the humbler, narrowly.",
            "mild_success": "A draw, and you're both given a smaller scarf.",
            "mild_failure": "She praises your humbleness back, even harder.",
            "failure": "You're caught looking pleased.",
            "critical_failure": "You win and mention it.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Wear the sack",
            "description": "The itchy one.",
            "critical_success": "You wear it so well that others ask where you got it. The elders declare a miracle.",
            "success": "A very humble effort.",
            "mild_success": "You scratch, humbly.",
            "mild_failure": "It's a designer sack. Questions are asked.",
            "failure": "You come out in a rash.",
            "critical_failure": "It was the potato delivery.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Walk away from all this",
            "description": "The other doors stay shut.",
            "critical_success": "They give you a send-off so good you keep the presents.",
            "success": "A clean break, and a good night's sleep.",
            "mild_success": "They let you go, sulkily.",
            "mild_failure": "You leave, but forget your coat and have to go back.",
            "failure": "It takes four meetings before you're allowed to leave.",
            "critical_failure": "They take it badly and follow you about for a week.",
            "choice_sets": {"flags": ["-path_llama", "-llama_follower"]},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
