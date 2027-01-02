# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_rock_legend_next_door [celebrity_encounters/rock_legend_next_door.py]: join_the_jam_session on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_rock_legend_next_door, when "join_the_jam_session" went badly.

EVENT = {
    "id": "after_celeb_rock_legend_next_door_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_rock_legend_next_door",
        "option": "join_the_jam_session",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "The Petition",
    "description": "Your music night with Grizzle Thornbury ended in disaster. Now a neighbour is at your door with **a petition to make him move away**, and a pen.",
    "options": [
        {
            "label": "Sign it",
            "description": "Some sleep would be nice",
            "critical_success": "Grizzle takes it very well, makes his house soundproof and sends the whole road ear muffs and a food basket.",
            "success": "He agrees to stop at midnight. Bliss.",
            "mild_success": "He agrees to stop at three.",
            "mild_failure": "He reads your name and plays something sad and hurt.",
            "failure": "He writes a song about you. It's ten minutes long.",
            "critical_failure": "His farewell concert, in protest, cracks your front window.",
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"stress": 20, "social": "-S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Refuse to sign",
            "description": "He seemed lovely",
            "critical_success": "Grizzle hears, and is so moved that he gives you a gold disc that fetches a lovely sum.",
            "success": "He thanks you with a quiet song on his plain guitar.",
            "mild_success": "He thanks you with a loud one.",
            "mild_failure": "The neighbour puts you on a second petition.",
            "failure": "He celebrates your loyalty with fireworks, again.",
            "critical_failure": "He moves his drum kit against your wall as a mark of friendship.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "standing": {"mild_failure": {"neighbours": "-1"}, "failure": {"neighbours": "-1"}},
        },
        {
            "label": "Help both sides agree",
            "key": "broker_a_peace",
            "description": "Tea, biscuits, a timetable",
            "critical_success": "Grizzle agrees to Saturdays only, and the street throws a party to hear him.",
            "success": "A rota is agreed. Everyone signs it.",
            "mild_success": "Peace, apart from the bagpipe attachment.",
            "mild_failure": "Both sides now blame you.",
            "failure": "Grizzle brings the guitar to the talks.",
            "critical_failure": "The talks end with stage fireworks and the teacups don't survive.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
    ],
}
