# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_youth_club [bureaucracy/council_youth_club.py]: speak_up_for_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows council_youth_club, when "speak_up_for_it" went badly.

EVENT = {
    "id": "after_council_youth_club_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_youth_club",
        "option": "speak_up_for_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Clearing the Cupboard",
    "description": "Your speech for the youth club went wrong, and you still feel bad. Now you're asked to help **clear out its cupboard**, one-legged ping-pong table and all.",
    "options": [
        {
            "label": "Save the table",
            "description": "Find it three more legs",
            "critical_success": "Restored, it's a thing of beauty. There's a tournament, a crowd and a fresh wave of support for the club.",
            "success": "Four legs. People are already playing.",
            "mild_success": "Three legs and a phone book. Tradition is kept.",
            "mild_failure": "The new leg is a different length.",
            "failure": "It folds up on your fingers.",
            "critical_failure": "It collapses through the display case, which you're asked to replace.",
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"stress": "+S", "health": "-S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Go through the boxes",
            "description": "Decades of lost property",
            "critical_success": "You find the first ever photos, and the whole town gets tearful. A raffle of the odd bits makes a surprising amount, and they insist you take a share.",
            "success": "Old trophies, happy memories.",
            "mild_success": "Mostly odd socks and one nice badge.",
            "mild_failure": "You find something that was a sandwich.",
            "failure": "A shelf of board games lands on you.",
            "critical_failure": "You bin the one box everyone wanted.",
            "critical_success_effects": {"money": 150},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Start a club at yours",
            "description": "Squash in the garden",
            "critical_success": "It's a roaring success. Someone's grandad teaches darts and the neighbours bring cake.",
            "success": "A few turn up. It's a start.",
            "mild_success": "One person comes and stays very late.",
            "mild_failure": "The squash runs out in minutes.",
            "failure": "Far too many turn up and the fence goes.",
            "critical_failure": "A football goes through three windows, none of them yours, all on your bill.",
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
    ],
}
