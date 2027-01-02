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
    "description": "The council has written about your shopping list. All of it has been approved. An officer with an ID card round their neck is at your door to make sure that 'eggs, loo roll, something nice' is done as agreed.",
    "options": [
        {
            "label": "Carry out the list",
            "description": "To the letter.",
            "critical_success": "The officer is so impressed by your choice of 'something nice' that the council reimburses the lot.",
            "success": "Done in an hour. The officer ticks every box and shakes your hand.",
            "mild_success": "Done, apart from a dispute over whether it was nice enough.",
            "mild_failure": "The officer rejects your eggs as the wrong size.",
            "failure": "You buy the wrong loo roll and must ask for permission to change the list.",
            "critical_failure": "The committee must decide what 'something nice' means, and you're holding it while they do.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Make a complaint",
            "key": "lodge_an_objection",
            "description": "It was only a list.",
            "critical_success": "The council agrees with your complaint, and sends you a chocolate coin for your trouble.",
            "success": "They agree it was a mistake and cancel the eggs.",
            "mild_success": "They cancel the eggs but insist on the loo roll.",
            "mild_failure": "Complaints must be written on a shopping list.",
            "failure": "Your complaint is approved, which means you now have to do it.",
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
            "success": "He signs next to 'biscuits' and you're given a tin.",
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
