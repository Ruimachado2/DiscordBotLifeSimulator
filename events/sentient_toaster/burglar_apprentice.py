# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   toaster_night_watch [sentient_toaster/toaster_night_watch.py]: make_the_burglar_breakfast on a big win (in 6 to 15 days)
# May book:
#   toaster_second_slice [sentient_toaster/second_slice.py]: let_crumbles_take_them_on on a big win (in 5 to 14 days), if its conditions hold
# --- End of story links ---

# The Reformed Burglar

EVENT = {
    "id": "toaster_burglar_apprentice",
    "title": "The Reformed Burglar",
    "description": "The burglar you gave breakfast to is back, in a clean shirt, by the front door this time. They've stopped stealing. They would like Crumbles to teach them catering.",
    "after": {
        "event": "toaster_night_watch",
        "option": "make_the_burglar_breakfast",
        "outcome": "big_win",
        "in_days": [
            6,
            15,
        ],
    },
    "once": True,
    "conditions": {
        "flags": ["pet_toaster"],
        "pets": {
            "min": 1,
        },
    },
    "options": [
        {
            "label": "Let Crumbles take them on",
            "description": "Lesson one: browning.",
            "critical_success": "They open a little cafe called The Second Slice, and you get a share for the rest of the month.",
            "success": "A fine pupil. They leave you an envelope for the lessons.",
            "mild_success": "They're keen, and burn a lot.",
            "mild_failure": "Crumbles is a harsh teacher and there are tears.",
            "failure": "A grease fire, a small one.",
            "critical_failure": "A large one. The kitchen needs painting.",
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Have them check your locks",
            "description": "A thief knows how thieves get in.",
            "critical_success": "They find six weak spots and a purse you lost down the back of the dresser.",
            "success": "Your house has never been safer.",
            "mild_success": "They mend one window and admire another.",
            "mild_failure": "They lock you out to prove a point.",
            "failure": "They test the back door until it comes off.",
            "critical_failure": "Bad habits are hard to stop. Your best spoons leave with them.",
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Wish them well from the step",
            "description": "No need to come in.",
            "critical_success": "They understand, and leave a hamper bought with their own wages, receipt included.",
            "success": "A warm handshake and off they go.",
            "mild_success": "An awkward little pause on the mat.",
            "mild_failure": "Crumbles thinks you were rude.",
            "failure": "Crumbles sulks for days about losing a pupil.",
            "critical_failure": "Crumbles goes with them for the afternoon without asking.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
        },
    ],
}
