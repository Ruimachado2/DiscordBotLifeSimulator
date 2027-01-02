# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_council_tax_band_review [bureaucracy/council_tax_band_review.py]: pretend_nobody_is_home on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows admin_council_tax_band_review, when "pretend_nobody_is_home" went badly.

EVENT = {
    "id": "after_admin_council_tax_band_review",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_council_tax_band_review",
        "option": "pretend_nobody_is_home",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"living": ["shared", "own_place"]},
    "title": "Proof You Live Here",
    "description": "You pretended to be out when the council man called, and he knew you were in. Now a fat envelope has arrived, labelled **'Proof That Someone Lives Here'**, with a drawing of your left ear.",
    "options": [
        {
            "label": "Appeal in person",
            "description": "Ears and all, at the town hall.",
            "critical_success": "You're so reasonable that they tear up the file, move you to a cheaper tax band and pay you back for the bother.",
            "success": "They hear you out and put the sketch in a drawer for ever.",
            "mild_success": "Your tax stays the same, but they let you keep the drawing.",
            "mild_failure": "They hold the sketch up next to your ear. It's a match.",
            "failure": "You're fined for wasting a morning, chiefly theirs.",
            "critical_failure": "You hide under the desk out of habit. This goes in a second envelope.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S"},
            "standing": {"success": {"council": "+1"}},
        },
        {
            "label": "Pay up quietly",
            "description": "Make it go away.",
            "critical_success": "You pay so quickly that they send back most of it with a letter saying how good you are.",
            "success": "Paid and done. The relief is lovely.",
            "mild_success": "Paid, with a small charge for the sketch.",
            "mild_failure": "Paid twice, somehow.",
            "failure": "Your payment is filed under 'Admission of Ears'.",
            "critical_failure": "They take it as a confession and add a late fee for every day you hid.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-M",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Send your own evidence",
            "description": "A sketch of his ear, from memory.",
            "critical_success": "Your portrait is so good that he frames it and marks your file 'closed, with thanks'.",
            "success": "He sees the funny side and drops the whole thing.",
            "mild_success": "He says the ear is wrong but the spirit is right.",
            "mild_failure": "He doesn't find it funny, slowly and at length.",
            "failure": "He passes it to a workmate whose job is dealing with rude people.",
            "critical_failure": "It breaks some local rule about drawing people, and there's a fine.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"failure": {"council": "-1"}},
        },
    ],
}
