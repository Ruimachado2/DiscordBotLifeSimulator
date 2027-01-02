# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   allot_waiting_list [allotments/waiting_list.py]: dig_the_whole_lot_over on a win (in 3 days)
# --- End of story links ---

# The Courgette Avalanche

EVENT = {
    "id": "allot_first_harvest",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Courgette Avalanche",
    "after": {
        "event": "allot_waiting_list",
        "option": "dig_the_whole_lot_over",
        "outcome": "win",
        "in_days": 3,
    },
    "description": (
        "All that digging on Plot 14 has had a surprising result. The courgettes have arrived, all at once, and there are far more of them than any one person could eat."
    ),
    "options": [
        {
            "label": "Leave them on doorsteps",
            "description": "Go at sunrise. Do not be seen.",
            "critical_success": "The street wakes to courgettes and decides it is a charming tradition with you at the heart of it.",
            "success": "Every doorstep gets two. Several people are genuinely pleased.",
            "mild_success": "You unload most of them. A few come back overnight with a polite note.",
            "mild_failure": "You are spotted at number 8 and have to make conversation while holding six courgettes.",
            "failure": "The neighbours organise. By evening every courgette is back on your doorstep, plus some.",
            "critical_failure": "A doorbell camera catches you, and you become known as the secret vegetable visitor. There is a meeting.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Run an honesty stall",
            "description": "A table, a money jar and trust in people.",
            "critical_success": "The jar overflows. Somebody leaves a note saying your courgettes changed their week.",
            "success": "You sell the lot and the jar rattles very satisfyingly.",
            "mild_success": "You sell a few. The jar also contains a button and half a mint.",
            "mild_failure": "Nothing sells, though somebody has kindly added three courgettes to the table.",
            "failure": "The jar is gone, and so is the table. The courgettes remain.",
            "critical_failure": "The council says you are running a market without permission and fines you beside your own vegetables.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-XS", "critical_failure": -100},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Eat every last one",
            "description": "Soup, bread, cake, despair.",
            "critical_success": "You invent a courgette cake so good that nobody believes what is in it, including you.",
            "success": "You eat very well for a week and feel smug about your vitamins.",
            "mild_success": "You get through most of them. The last few you stare at.",
            "mild_failure": "By the fourth courgette meal you have started apologising to the fridge.",
            "failure": "Courgette soup, again. Something in your spirit goes soft and watery.",
            "critical_failure": "You eat a bitter one and spend the night in a long discussion with the bathroom.",
            "checks": {"health": 1},
            "effects": {"health": "+M"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
            "critical_failure_effects": {"health": -25},
        },
    ],
}
