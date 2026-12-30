# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_electoral_roll_reminders [bureaucracy/electoral_roll_reminders.py]: frame_the_please_letter on a win (in 2 to 8 days)
# May book:
#   then_admin_electoral_roll_reminders [bureaucracy/then_admin_electoral_roll_reminders.py]: lend_it_gladly on a win (in 2 to 8 days)
# --- End of story links ---

# Follows admin_electoral_roll_reminders, when "frame_the_please_letter" went well.

EVENT = {
    "id": "after_admin_electoral_roll_reminders",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_electoral_roll_reminders",
        "option": "frame_the_please_letter",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Please Letter Draws a Crowd",
    "description": "Your **framed 'Please' letter** has become a talking point. A woman from the little town museum has come round and would like to borrow it for an exhibition called 'Feelings of the Town Hall'.",
    "options": [
        {
            "label": "Lend it gladly",
            "description": "For the good of history",
            "critical_success": "It's the star of the show. People queue to sigh at it and you're given a free tea mug for life.",
            "success": "It looks splendid under a little light, with your name on a card.",
            "mild_success": "It's hung beside the lavatories, but still.",
            "mild_failure": "It's labelled as belonging to somebody else.",
            "failure": "The museum loses it for a week and you fret.",
            "critical_failure": "It comes back with the glass in pieces and a sorry note.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Charge a small loan fee",
            "description": "Art is art",
            "critical_success": "They pay up happily and sell postcards of it, with a cut for you.",
            "success": "A modest fee and a handshake.",
            "mild_success": "They pay half and give you a tote bag.",
            "mild_failure": "They say the budget is one biscuit.",
            "failure": "They decide to borrow a parking ticket from somebody else.",
            "critical_failure": "Word gets round that you're profiting from a clerk's despair.",
            "effects": {"money": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "conduct": "selfish",
        },
        {
            "label": "Take it to the clerk who sent it",
            "description": "Perhaps they need to see it",
            "critical_success": "The clerk bursts into happy tears. Nobody has ever kept a letter. You get a hug and a tin of fudge.",
            "success": "They're touched, and you part as friends.",
            "mild_success": "They're pleased, if a little embarrassed.",
            "mild_failure": "The clerk thinks you've come to complain.",
            "failure": "The clerk says please don't, and then 'please' again.",
            "critical_failure": "The sight of it sets them off, and you're sent to fill in a form for causing it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"council": "+2"},
                "success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
    ],
}
