# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   twilight_jumble_sale [twilight/jumble_sale_own_things.py]: buy_it_all_back on a win (in 2 to 8 days)
# --- End of story links ---

# Follows twilight_jumble_sale, when "buy_it_all_back" went well.

EVENT = {
    "id": "after_twilight_jumble_sale_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "twilight_jumble_sale",
        "option": "buy_it_all_back",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "senior",
    ],
    "title": "Something in the Teapot",
    "description": "You bought your own teapot back from the jumble sale. Making a pot today, you find something **rattling inside**: a tightly folded note and a small key.\n\nThe handwriting is yours, from a very long time ago. It says 'You'll have forgotten.'",
    "options": [
        {
            "label": "Hunt for the lock",
            "description": "Try every box in the house.",
            "critical_success": "It opens a tin in the back of the wardrobe, stuffed with savings you hid from yourself. Bless you.",
            "success": "It opens a box of old letters and snapshots. A lovely afternoon.",
            "mild_success": "It opens a case containing one glove and a ticket stub.",
            "mild_failure": "It fits nothing, though you find your reading glasses.",
            "failure": "You hurt yourself moving boxes.",
            "critical_failure": "You force the wrong lock and break a perfectly good cabinet.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "money_gained": {"critical_success": "+L"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Remember it properly",
            "description": "Sit quietly and think.",
            "critical_success": "It all comes back, sharp and golden, and you laugh till the tea goes cold. Your mind feels years younger.",
            "success": "You remember most of it, and it was a good day.",
            "mild_success": "You remember a red bus and nothing else.",
            "mild_failure": "You remember something else entirely, and it was embarrassing.",
            "failure": "You worry about it all night.",
            "critical_failure": "You become convinced you buried something, and dig up the whole lawn.",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": -15},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Write a new note",
            "description": "Pass it on to whoever buys the teapot next.",
            "critical_success": "Your note is so warm and wise that you feel entirely at peace, and you tuck a smile in with it.",
            "success": "A cheerful few lines. Very satisfying.",
            "mild_success": "You write half a page and lose your pen.",
            "mild_failure": "You can't think of anything but the price of coal.",
            "failure": "The note goes soggy in the next brew, and you drink most of it.",
            "critical_failure": "You pop your pension money in with it by mistake and can't think where it went.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
