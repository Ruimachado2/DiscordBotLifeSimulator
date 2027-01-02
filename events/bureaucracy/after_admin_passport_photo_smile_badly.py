# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_passport_photo_smile [bureaucracy/passport_photo_smile.py]: argue_the_rules on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows admin_passport_photo_smile, when "argue_the_rules" went badly.

EVENT = {
    "id": "after_admin_passport_photo_smile_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_passport_photo_smile",
        "option": "argue_the_rules",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Blank Face Practice",
    "description": "Arguing about your 'expression' got you nowhere, so it's back to the booth. This time you'll need **a face with nothing in it**.",
    "options": [
        {
            "label": "Practise in the mirror",
            "description": "Think of nothing at all",
            "critical_success": "You achieve a face so blank that the clerk calls colleagues to admire it.",
            "success": "Flat, calm, accepted.",
            "mild_success": "Accepted, though one eyebrow is clearly thinking.",
            "mild_failure": "You get bored halfway and smile.",
            "failure": "Trying not to smile produces a sort of snarl.",
            "critical_failure": "You go so blank you nod off, and the booth takes four photos of the top of your head.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-XS",
            },
        },
        {
            "label": "Think about timetables",
            "description": "Something properly dull",
            "critical_success": "One thought about the number 6 bus and your face switches off. Perfect on the first flash.",
            "success": "Dull thoughts, fine photo.",
            "mild_success": "It works, but you look ten years older.",
            "mild_failure": "You find an interesting bit of timetable.",
            "failure": "You remember a bus you missed and look terrified.",
            "critical_failure": "You start to weep in the booth. Weeping is definitely an expression.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Wear a disguise of dullness",
            "description": "Grey jumper, flat hair",
            "critical_success": "You're so forgettable that the clerk processes you twice and apologises with a refund.",
            "success": "Passed. You barely notice yourself.",
            "mild_success": "Passed, but your friends will never accept it's you.",
            "mild_failure": "The jumper is grey with a cheerful duck on it.",
            "failure": "The static lifts your hair into an expression of its own.",
            "critical_failure": "The photo comes out as just the curtain.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "stress": 15},
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"mild_failure": "-XS", "failure": "-XS"},
        },
    ],
}
