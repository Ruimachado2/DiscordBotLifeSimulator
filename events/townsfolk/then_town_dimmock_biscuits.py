# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_town_dimmock_biscuits [townsfolk/after_town_dimmock_biscuits.py]: accept_the_jam_lid on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_town_dimmock_biscuits, when "accept_the_jam_lid" went badly.

EVENT = {
    "id": "then_town_dimmock_biscuits",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_town_dimmock_biscuits",
        "option": "accept_the_jam_lid",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Deputy Training",
    "description": "**Your first go as Inspector Dimmock's deputy went badly.** He isn't cross. He feels you were thrown in without training, and he has arrived with a magnifying glass, a whistle and a packed lunch.",
    "options": [
        {
            "label": "Train with him",
            "description": "Observation, then sandwiches",
            "critical_success": "You spot a missing garden gnome before he does, and there's a small reward that he insists is yours.",
            "success": "You learn to look at things slowly.",
            "mild_success": "You pass the test on Lunch.",
            "mild_failure": "He makes you describe a hedge for an hour.",
            "failure": "You blow the whistle indoors.",
            "critical_failure": "You take a fingerprint with his sandwich.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Hand back the lid",
            "description": "With full honours",
            "critical_success": "He takes it back with a little speech so lovely that you're both misty, then treats you to a cake.",
            "success": "He salutes and pockets it.",
            "mild_success": "He takes it, but leaves you the whistle.",
            "mild_failure": "He thinks you're covering for somebody.",
            "failure": "He needs it in writing, three times.",
            "critical_failure": "The lid rolls under the dresser and you're both on the floor until dark.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
        {
            "label": "Suggest he trains you at the café",
            "description": "Somewhere with buns",
            "critical_success": "Dimmock solves his first case in weeks over a bun, credits you entirely and the town cheers.",
            "success": "Very pleasant, very little policing.",
            "mild_success": "You each pay for your own.",
            "mild_failure": "You pay for his.",
            "failure": "He questions the waitress until she stops serving you.",
            "critical_failure": "He declares the café a crime scene, with you in it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
        },
    ],
}
