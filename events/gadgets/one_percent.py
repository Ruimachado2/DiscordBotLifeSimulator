# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_tech_one_percent [gadgets/after_tech_one_percent.py]: beg_for_a_charger on a win (in 2 to 8 days)
#   after_tech_one_percent_badly [gadgets/after_tech_one_percent_badly.py]: beg_for_a_charger on a loss (in 2 to 8 days)
# --- End of story links ---

# One Per Cent

EVENT = {
    "id": "tech_one_percent",
    "stages": ["teen", "young_adult", "adult"],
    "title": "One Per Cent",
    "description": (
        "Your battery says one per cent. You are miles from a charger, and you have exactly one "
        "important thing left to do."
    ),
    "options": [
        {
            "label": "Send the important message",
            "description": "Type like the wind.",
            "critical_success": "It sends, the battery stays at one per cent for three more days and you begin to suspect you're chosen.",
            "success": "Sent, with a whole second to spare.",
            "mild_success": "Half of it sends. The main idea gets through.",
            "mild_failure": "It dies on the last word.",
            "failure": "Only the word 'urgent' gets through. There's considerable panic.",
            "critical_failure": "It sends a photo of the inside of your nostril instead.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Beg for a charger",
            "description": "Someone here must have one.",
            "critical_success": "A stranger lends a charger, then a sandwich, then becomes a regular feature of your week.",
            "success": "The woman in the cafe plugs you in and asks for nothing.",
            "mild_success": "You're lent a charger that only works if held at an angle.",
            "mild_failure": "Every charger offered has the wrong end.",
            "failure": "You're told the sockets are for customers, and buy something you didn't want.",
            "critical_failure": "You unplug something to make room. It was the cafe's entire till, and they want compensating.",
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Rub it for warmth",
            "description": "An old trick someone made up.",
            "critical_success": "It shoots up to a hundred per cent and stays there, humming. You tell no one.",
            "success": "You coax out another five per cent. Science cannot say.",
            "mild_success": "Two per cent. A victory of sorts.",
            "mild_failure": "Nothing happens except that people stare.",
            "failure": "You build up a charge and get a sharp zap off the next door handle.",
            "critical_failure": "The phone gets hot, sulks and won't turn on until it feels respected.",
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "failure_sets": {"flags": ["mood_electrified"]},
        },
    ],
}
