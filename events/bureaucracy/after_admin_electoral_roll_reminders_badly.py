# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_electoral_roll_reminders [bureaucracy/electoral_roll_reminders.py]: frame_the_please_letter on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows admin_electoral_roll_reminders, when "frame_the_please_letter" went badly.

EVENT = {
    "id": "after_admin_electoral_roll_reminders_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_electoral_roll_reminders",
        "option": "frame_the_please_letter",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Man Who Said Please",
    "description": "You framed the 'Please' letter instead of answering it. Now a **small, tired man from the council** is at the door, asking very quietly who lives here.",
    "options": [
        {
            "label": "Tell him, over tea",
            "description": "Put him out of his misery",
            "critical_success": "He weeps with relief into a custard cream and sorts two other forms for you on the spot.",
            "success": "Name, address, done. He thanks you from the bottom of his heart.",
            "mild_success": "He gets his answer, and then stays for a third cup.",
            "mild_failure": "His pen has run out and so has yours.",
            "failure": "You spill the tea over the only copy of the register.",
            "critical_failure": "You tell him so much that he registers your garden gnome to vote, and there's a fine.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"council": "+1"}, "success": {"council": "+1"}},
        },
        {
            "label": "Show him the frame",
            "description": "He'll want to see this",
            "critical_success": "He's never been so honoured. His office asks to borrow it, and pays for the privilege.",
            "success": "He laughs for the first time since spring and takes your details as an afterthought.",
            "mild_success": "He's touched, and a bit hurt.",
            "mild_failure": "He reads it, sits on the step and can't go on.",
            "failure": "He says the letter is council property and takes it, frame and all.",
            "critical_failure": "He drops the frame, and bills you for tripping him with it.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Say you're just visiting",
            "description": "Occupier? Never met one",
            "critical_success": "He believes you, strikes the address off and you never get another letter of any kind.",
            "success": "He shrugs, makes a note and goes.",
            "mild_success": "He goes, but slowly, looking at your slippers.",
            "mild_failure": "He asks who owns the slippers.",
            "failure": "He settles on the wall to wait for the real occupier.",
            "critical_failure": "He catches you taking in your own milk. There's a fine.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-M"},
            "standing": {"failure": {"council": "-1"}, "critical_failure": {"council": "-1"}},
        },
    ],
}
