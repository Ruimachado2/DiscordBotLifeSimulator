# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_mobile_library [bureaucracy/council_mobile_library.py]: borrow_as_much_as_you_can on a loss (in 2 to 8 days)
# May book:
#   then_council_mobile_library [bureaucracy/then_council_mobile_library.py]: volunteer_to_stamp_books on a win (in 2 to 8 days)
# --- End of story links ---

# Follows council_mobile_library, when "borrow_as_much_as_you_can" went badly.

EVENT = {
    "id": "after_council_mobile_library",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_mobile_library",
        "option": "borrow_as_much_as_you_can",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Overdue and Overwhelmed",
    "description": "Your **great borrowing spree at the mobile library** did not go smoothly. The librarian has sent a very quiet note: there are a few questions about your account, and would you step aboard the van.",
    "options": [
        {
            "label": "Explain everything",
            "description": "In a whisper",
            "critical_success": "She listens, smiles, clears your record and slips you a brand new paperback.",
            "success": "It's all straightened out in soft voices.",
            "mild_success": "It's sorted, with one small mark beside your name.",
            "mild_failure": "You whisper the wrong date and it gets muddled.",
            "failure": "You're asked to sit until you remember which book was which.",
            "critical_failure": "The explaining uncovers a charge nobody can account for, and it's yours.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Volunteer to stamp books",
            "description": "Work your way back into favour",
            "critical_success": "You're a natural with a date stamp. The town queues and the librarian calls you a treasure.",
            "success": "A lovely morning of thumps and ink.",
            "mild_success": "You stamp mostly books and one sleeve.",
            "mild_failure": "You stamp next year's date on everything.",
            "failure": "The ink pad goes over a local history shelf.",
            "critical_failure": "You lock the returns box with your lunch and the keys inside.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Return the lot and run",
            "description": "Soft shoes, fast exit",
            "critical_success": "The pile is so neat that all is forgiven before you reach the corner.",
            "success": "They're all back and nothing more is said.",
            "mild_success": "All back but one, which turns up in the fridge.",
            "mild_failure": "A book falls, and she says your name, gently.",
            "failure": "You post them in the wrong box and they're soaked.",
            "critical_failure": "You run into the van step and bruise your shin, and the fines still follow.",
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
