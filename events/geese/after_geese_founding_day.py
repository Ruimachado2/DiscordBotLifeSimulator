# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_founding_day [geese/founding_day.py]: cheer_very_loudly_to_make_up_for_it on a win (in 2 to 8 days)
# May book:
#   then_geese_founding_day [geese/then_geese_founding_day.py]: bring_the_neighbours on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows geese_founding_day, when "cheer_very_loudly_to_make_up_for_it" went well.

EVENT = {
    "id": "after_geese_founding_day",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_founding_day",
        "option": "cheer_very_loudly_to_make_up_for_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "By Appointment, Official Cheerer",
    "description": "The geese loved your loud Founding Day cheer. A small group of them has now asked you to **cheer at the grand opening of a puddle**.",
    "options": [
        {
            "label": "Give it everything",
            "description": "A puddle deserves a proper send-off.",
            "critical_success": "Your cheer ripples the water beautifully and the geese name the puddle's edge in your honour.",
            "success": "A fine hooray. The geese are thrilled.",
            "mild_success": "A good cheer, but your voice goes rough at the end.",
            "mild_failure": "You cheer before the ribbon is cut.",
            "failure": "Your voice gives out and you squeak.",
            "critical_failure": "You cheer so hard that you fall in the puddle, which counts as opening it yourself.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"health": 1},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Bring the neighbours",
            "description": "A crowd of cheerers.",
            "critical_success": "The whole street roars, and there are refreshments after. Nobody has had such a day.",
            "success": "A splendid turnout, with flags.",
            "mild_success": "A few come, and clap politely.",
            "mild_failure": "They turn up late and cheer a passing bin lorry.",
            "failure": "They ask why, loudly, during the speeches.",
            "critical_failure": "They bring bread as a joke. It is not taken as one.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "checks": {"social": 1},
            "standing": {
                "critical_success": {"geese": "+1", "neighbours": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Decline with a note",
            "description": "Your voice needs a rest.",
            "critical_success": "Your note is so kind that they proudly pin it up in the best spot.",
            "success": "They accept it and send you a sprig of watercress.",
            "mild_success": "They accept, with visible disappointment.",
            "mild_failure": "They turn up to hear you say it in person.",
            "failure": "They read your note aloud and decide it sounds rude.",
            "critical_failure": "They hold the opening outside your window so that you can't miss it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-1"}},
        },
    ],
}
