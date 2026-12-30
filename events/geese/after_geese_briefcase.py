# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_briefcase [geese/briefcase.py]: leave_it_exactly_where_it_is on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows geese_briefcase, when "leave_it_exactly_where_it_is" went badly.

EVENT = {
    "id": "after_geese_briefcase",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_briefcase",
        "option": "leave_it_exactly_where_it_is",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Where Were You on the Day of the Briefcase?",
    "description": "That **briefcase on the park bench** did not leave your life when you left it. A notice has been pushed under your door. The Assembly invites you to say exactly what you saw.",
    "options": [
        {
            "label": "Give a full statement",
            "description": "Everything, in order.",
            "critical_success": "Your statement is so precise that the case is closed, and you're thanked with an old silver coin.",
            "success": "They take your word for it.",
            "mild_success": "They believe most of it.",
            "mild_failure": "They want it again, slower.",
            "failure": "Your times don't add up and they make a note.",
            "critical_failure": "You say 'some bird' and the hearing turns very cold.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "mild_success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Join the search",
            "description": "Feet on the ground.",
            "critical_success": "You turn over the right bush and find papers nobody else could. The Assembly bows to you.",
            "success": "A helpful morning's looking, noted with approval.",
            "mild_success": "You find a different briefcase. It's something.",
            "mild_failure": "You find nothing but mud.",
            "failure": "You tread on a clue.",
            "critical_failure": "You fall in the pond holding the evidence bag, and your shoes are done for.",
            "effects": {"social": "+S", "fitness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Stay away",
            "description": "You know nothing.",
            "critical_success": "The matter is quietly dropped, and you sleep beautifully.",
            "success": "Nothing more happens, for now.",
            "mild_success": "A goose watches your window for an evening.",
            "mild_failure": "There's honking at dawn.",
            "failure": "They put your absence in writing.",
            "critical_failure": "You're found guilty of not turning up, and fined in bread you have to buy.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-XS"},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-2"}},
        },
    ],
}
