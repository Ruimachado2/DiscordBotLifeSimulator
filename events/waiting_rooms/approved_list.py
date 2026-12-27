# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_window_shut [waiting_rooms/window_shut.py]: post_your_form_under_it on mild failure (in 2 to 6 days)
# --- End of story links ---

# Approved

EVENT = {
    "id": "wait_approved_list",
    "faction": "council",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "wait_window_shut",
        "option": "post_your_form_under_it",
        "outcome": "mild_failure",
        "in_days": [2, 6],
    },
    "title": "Approved",
    "description": "The council has written about your shopping list. It has been approved in full. An officer with a lanyard is on the step to see that 'eggs, loo roll, something nice' is carried out as agreed.",
    "options": [
        {
            "label": "Carry out the list",
            "description": "To the letter.",
            "critical_success": "The officer is so impressed by your choice of 'something nice' that the council reimburses the lot.",
            "success": "Done in an hour. The officer ticks every box and shakes your hand.",
            "mild_success": "Done, apart from a dispute over whether it was nice enough.",
            "mild_failure": "The officer rejects your eggs as the wrong size.",
            "failure": "You buy the wrong loo roll and must apply to vary the list.",
            "critical_failure": "'Something nice' goes to committee, and you're holding it while they decide.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Lodge an objection",
            "description": "It was only a list.",
            "critical_success": "The objection is upheld, and you're sent a chocolate coin for your trouble.",
            "success": "They agree it was a mistake and cancel the eggs.",
            "mild_success": "They cancel the eggs but insist on the loo roll.",
            "mild_failure": "Objections must be made on a shopping list.",
            "failure": "Your objection is approved, which makes it compulsory.",
            "critical_failure": "They approve every list in your house, including your nan's from 2004.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Add to it while he waits",
            "description": "Why stop at eggs?",
            "critical_success": "He approves 'a pony' without reading it, then has to honour it with a very nice voucher.",
            "success": "He initials 'biscuits' and you're given a tin.",
            "mild_success": "He allows one extra item: string.",
            "mild_failure": "He crosses off 'something nice'.",
            "failure": "Each addition restarts the process from the beginning.",
            "critical_failure": "He reports you for attempted list fraud.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
            "sets": {"rep": {"council": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}},
        },
    ],
}
