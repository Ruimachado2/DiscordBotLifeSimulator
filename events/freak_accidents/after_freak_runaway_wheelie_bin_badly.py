# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_runaway_wheelie_bin [freak_accidents/runaway_wheelie_bin.py]: step_calmly_aside on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_runaway_wheelie_bin, when "step_calmly_aside" went badly.

EVENT = {
    "id": "after_freak_runaway_wheelie_bin_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_runaway_wheelie_bin",
        "option": "step_calmly_aside",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Incident Form 9B",
    "description": "You still have the bruises from stepping aside on Cranberry Hill, and the council has heard. They've sent **an accident form with fifty-two boxes**, including 'Did you provoke the bin?'",
    "options": [
        {
            "label": "Fill in every box",
            "description": "Truthfully, in black ink.",
            "critical_success": "The form is so thorough that the council pays out and gives you a certificate for penmanship.",
            "success": "They send a small sum and an apology.",
            "mild_success": "They send a leaflet about hills.",
            "mild_failure": "It comes back because box 40 is filled in with blue ink.",
            "failure": "They decide you did provoke the bin.",
            "critical_failure": "The council fines you for obstructing refuse.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Exaggerate a bit",
            "description": "That bin was the size of a bus.",
            "critical_success": "Your account is so gripping that they pay up without a single question.",
            "success": "A healthy cheque arrives.",
            "mild_success": "They knock off most of it for 'drama'.",
            "mild_failure": "They ask for the bus's registration.",
            "failure": "A witness says you're fine.",
            "critical_failure": "They have footage, and you're fined for fibbing on an official form.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"failure": {"council": "-1"}, "critical_failure": {"council": "-2"}},
        },
        {
            "label": "Campaign for bin brakes",
            "description": "No one else should suffer.",
            "critical_success": "The council fits every bin on the hill with a brake and names the scheme after you.",
            "success": "A petition, a meeting and a promise.",
            "mild_success": "A few signatures and a warm feeling.",
            "mild_failure": "The council sets up a group to think about setting up a group.",
            "failure": "The residents like their bins free.",
            "critical_failure": "Your demonstration bin escapes and hits the mayor's flower tubs, which you replace.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
    ],
}
