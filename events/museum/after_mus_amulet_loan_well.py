# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_amulet_loan [museum/amulet_loan.py]: wear_it_all_day on a win (in 2 to 8 days)
# --- End of story links ---

# Follows mus_amulet_loan, when "wear_it_all_day" went well.

EVENT = {
    "id": "after_mus_amulet_loan_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "mus_amulet_loan",
        "option": "wear_it_all_day",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Tooth Wants You Back",
    "description": "You **wore the lucky tooth all day** and it did you a good turn. Now the museum rings to say the tooth has been rattling in its case ever since, pointing your way.",
    "options": [
        {
            "label": "Borrow it again",
            "description": "One more lucky day",
            "critical_success": "Everything goes your way, and an old savings prize you forgot about pays out. The tooth goes back happy.",
            "success": "A second lucky day, with a free bun and a dry walk home.",
            "mild_success": "The luck is faint: the kettle boils quickly.",
            "mild_failure": "It's off duty. A pigeon notices you.",
            "failure": "The luck goes the wrong way and you step in everything.",
            "critical_failure": "The string snaps, the tooth bounces down a drain and you pay the museum for its rescue.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Research whose it was",
            "description": "UNVERIFIED means nobody has checked, for now",
            "critical_success": "You find an old record book that pleases the museum manager so much that she pays you a reward.",
            "success": "You add three good facts to the label and feel clever.",
            "mild_success": "You narrow it down to 'something with a mouth'.",
            "mild_failure": "A day in the old records produces only sneezing.",
            "failure": "You drop a heavy record book on your toe.",
            "critical_failure": "You declare it a potato. The museum is deeply upset.",
            "effects": {"intelligence": "+M", "happiness": "+XS"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Tell it to stay put",
            "description": "Luck shouldn't be greedy",
            "critical_success": "The rattling stops at once, and a little luck stays with you as thanks.",
            "success": "You speak firmly to the case and it settles down.",
            "mild_success": "It quietens until your back is turned.",
            "mild_failure": "Visitors stare as you lecture a tooth.",
            "failure": "It rattles louder and the curator blames you.",
            "critical_failure": "The case cracks and you're asked to cover the glass.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
