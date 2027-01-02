# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_council_mayor_bench [bureaucracy/after_council_mayor_bench.py]: hand_the_job_on on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_council_mayor_bench, when "hand_the_job_on" went badly.

EVENT = {
    "id": "then_council_mayor_bench",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_council_mayor_bench",
        "option": "hand_the_job_on",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Still in Charge of Drains",
    "description": "You **tried to give the job of drain person to someone else**, but you're still stuck with it. The lights in the alley are still out, and your neighbours are all in your kitchen looking hopeful.",
    "options": [
        {
            "label": "Sort the lights once and for all",
            "description": "Then, you tell them, never again.",
            "critical_success": "Mayor {mayor} sorts it out the next morning. The street is lit and grateful, and you are allowed to retire as a hero.",
            "success": "The lights go up and everyone's content.",
            "mild_success": "Only one lamp works, but it's right where it's needed.",
            "mild_failure": "You're sent from office to office until closing.",
            "failure": "The council fits a light in your window by mistake.",
            "critical_failure": "The wiring fuses the whole street and they look at you.",
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Make everyone an officer",
            "description": "If they're all in charge, you aren't.",
            "critical_success": "Secretary of Bulbs, Minister for Bins: they love it. They run it all without you from that day on.",
            "success": "They take a title each and go off pleased.",
            "mild_success": "Most accept. You're left as treasurer.",
            "mild_failure": "They all want to be chair.",
            "failure": "They vote you Officer for Officers.",
            "critical_failure": "The meeting lasts till dawn and eats your biscuits.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Resign with a flourish",
            "description": "Give up the job, and your torch.",
            "critical_success": "Your farewell is so dignified that they cheer and give you a tin of shortbread for your service.",
            "success": "They accept it, sadly but fairly.",
            "mild_success": "They accept it, pending a replacement.",
            "mild_failure": "They don't accept it.",
            "failure": "You drop the torch and it breaks.",
            "critical_failure": "They vote you in again before you've finished speaking.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "money_lost": {"failure": "-XS"},
        },
    ],
}
