# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_face_down [gadgets/face_down.py]: leave_it_where_it_is on a win (in 2 to 8 days)
# May book:
#   then_tech_face_down [gadgets/then_tech_face_down.py]: open_it_at_once on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows tech_face_down, when "leave_it_where_it_is" went well.

EVENT = {
    "id": "after_tech_face_down",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_face_down",
        "option": "leave_it_where_it_is",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Do Nothing and Wait",
    "description": "Leaving your fallen phone alone for a while worked out rather well. So when **an ominous brown envelope** lands on the mat, you wonder if the same method will do.",
    "options": [
        {
            "label": "Leave it on the mat",
            "description": "Don't look, don't lose.",
            "critical_success": "When you finally open it, the problem has sorted itself out and there's a small refund inside.",
            "success": "A week later it turns out to be about nothing at all.",
            "mild_success": "It's only mildly urgent by the time you look.",
            "mild_failure": "The envelope is followed by a second, browner one.",
            "failure": "There was a time limit. It has passed.",
            "critical_failure": "The envelopes now make such a big pile that the door won't open.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Open it at once",
            "description": "Be brave.",
            "critical_success": "It's a cheque, and a note praising your prompt nature. Who knew?",
            "success": "It's nothing much. You feel very grown-up.",
            "mild_success": "It's a dull form, but it's done by lunch.",
            "mild_failure": "It's a dull form with another dull form inside.",
            "failure": "It's addressed to the house next door and you've read all about their bunions.",
            "critical_failure": "It's a reminder about the reminder, with a small charge for both.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Hold it to the light",
            "description": "A careful compromise.",
            "critical_success": "You read the whole thing through the paper and deal with it without ever opening it.",
            "success": "You make out enough to know all is well.",
            "mild_success": "You see the word 'courtesy' and relax a little.",
            "mild_failure": "You see the word 'final' and nothing else.",
            "failure": "You set a corner alight on the lamp.",
            "critical_failure": "You read it backwards and spend the night packing for a move nobody asked for.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
    ],
}
