# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_double_booked_room [work/double_booked_room.py]: pull_rank_politely on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows work_double_booked_room, when "pull_rank_politely" went badly.

EVENT = {
    "id": "after_work_double_booked_room",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_double_booked_room",
        "option": "pull_rank_politely",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "The Fleeces Extend an Invitation",
    "description": "Since **the matching fleeces got the better of you** over Meeting Room Three, they seem to feel bad. A parcel arrives: a fleece in your size, and an invitation to their away day in a field.",
    "options": [
        {
            "label": "Put on the fleece",
            "description": "Join the winners.",
            "critical_success": "You're so good at raft building that they give you a prize envelope and a second fleece.",
            "success": "A jolly day. You're one of them now.",
            "mild_success": "It itches, but the sandwiches are fine.",
            "mild_failure": "You're picked for the trust fall.",
            "failure": "The raft is you.",
            "critical_failure": "You lead the whole team into a bog and they make you pay for eleven fleeces.",
            "effects": {"social": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Challenge them to a rematch",
            "description": "A tug of war, for honour.",
            "critical_success": "You win so gloriously that they sing a song about you and hand over the kitty.",
            "success": "You pull them clean off their feet.",
            "mild_success": "It's a draw. Honour mostly restored.",
            "mild_failure": "The rope burns.",
            "failure": "You're dragged through a cowpat, politely.",
            "critical_failure": "The rope snaps, you fly into the tea urn and they file another complaint.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Send it back with a note",
            "description": "Dignified to the end.",
            "critical_success": "Your note is so gracious that they send a hamper by way of surrender.",
            "success": "They reply warmly. No hard feelings.",
            "mild_success": "They return your note with a sticker on it.",
            "mild_failure": "They send a larger fleece.",
            "failure": "They arrive to talk it through, in a group.",
            "critical_failure": "They hold the away day on your front lawn so you needn't miss out.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
    ],
}
