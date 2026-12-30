# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_freak_hammock_flip [freak_accidents/after_freak_hammock_flip.py]: go_to_the_class on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_freak_hammock_flip, when "go_to_the_class" went badly.

EVENT = {
    "id": "then_freak_hammock_flip",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_freak_hammock_flip",
        "option": "go_to_the_class",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "One to One",
    "description": "Your visit to **HANGING YOGA** did not end well. The woman in leggings has sent a voice message, very calm: 'Nobody gets left upside down. Come for a private session, free.'",
    "options": [
        {
            "label": "Accept the session",
            "description": "Hang once more, with help.",
            "critical_success": "This time you float. She says she has never seen such a turnaround, and you feel years younger.",
            "success": "A patient hour. You come down the right way, at the right time.",
            "mild_success": "One decent pose and a biscuit.",
            "mild_failure": "She gets distracted by her phone while you're inverted.",
            "failure": "You swing gently into her spider plant.",
            "critical_failure": "Both of you end up in the same sling until the cleaner arrives.",
            "effects": {"health": "+M", "fitness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Invite her for tea instead",
            "description": "Feet on the floor.",
            "critical_success": "She turns out to be terrific fun and teaches you a kitchen-chair stretch that sorts your back.",
            "success": "A nice chat and not one person upside down.",
            "mild_success": "Pleasant enough, though she does the splits on your rug.",
            "mild_failure": "She only drinks something made of bark.",
            "failure": "She looks at your ceiling beams for far too long.",
            "critical_failure": "She installs a sling in your doorway while you fill the kettle, and you walk into it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Take up something flat",
            "description": "Bowls, perhaps.",
            "critical_success": "You discover a gift for bowls and the club gives you a trophy on your first day.",
            "success": "Flat, gentle and level. Just what you wanted.",
            "mild_success": "It's all right. Nobody spins.",
            "mild_failure": "The club has a waiting list and a dress code.",
            "failure": "You drop a bowl on your foot.",
            "critical_failure": "You send one through the clubhouse window.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
