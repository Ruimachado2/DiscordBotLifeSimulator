# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_cold_bucket_craze [fitness/cold_bucket_craze.py]: organise_a_team_bucket_day on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_cold_bucket_craze, when "organise_a_team_bucket_day" went badly.

EVENT = {
    "id": "after_fitness_cold_bucket_craze",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_cold_bucket_craze",
        "option": "organise_a_team_bucket_day",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "The Bucket Inquiry",
    "description": "Your **team bucket day** ended badly, and it has not been forgotten. A thick envelope arrives with a form: 'Incident of Wetness. Please describe your part.'",
    "options": [
        {
            "label": "Tell the whole truth",
            "description": "Every mop, every splash.",
            "critical_success": "Your account is so honest and funny that it's read out at the summer party, and you're given a voucher.",
            "success": "They thank you and close the file.",
            "mild_success": "They close it, after a short talk about floors.",
            "mild_failure": "You're asked for diagrams.",
            "failure": "Your honesty opens three further questions.",
            "critical_failure": "You're billed for the damp.",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Blame the bucket",
            "description": "It acted alone.",
            "critical_success": "They accept it entirely and the bucket is retired in disgrace.",
            "success": "A reasonable explanation, apparently.",
            "mild_success": "They accept it, but they don't look very sure.",
            "mild_failure": "They ask to interview the bucket.",
            "failure": "A witness has photos of you holding it.",
            "critical_failure": "The bucket is cleared and you're found guilty of saying untrue things about it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 15, "social": "-S"},
            "checks": {"social": 1},
            "conduct": "shifty",
        },
        {
            "label": "Offer to mop up properly",
            "description": "Make amends with a mop.",
            "critical_success": "You leave the place shining, and someone slips you a tip and a biscuit.",
            "success": "A good afternoon's mopping and all is forgiven.",
            "mild_success": "You do the obvious bits and call it done.",
            "mild_failure": "You mop yourself into a corner.",
            "failure": "You slip and add your own incident to the file.",
            "critical_failure": "You find the damp goes down two floors, and so do you.",
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
