# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_hammock_flip [freak_accidents/hammock_flip.py]: turn_it_into_a_stretch on a win (in 2 to 8 days)
# --- End of story links ---

# Follows freak_hammock_flip, when "turn_it_into_a_stretch" went well.

EVENT = {
    "id": "after_freak_hammock_flip_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_hammock_flip",
        "option": "turn_it_into_a_stretch",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Bad Back Calls",
    "description": "Hanging upside down in your hammock did you a power of good, and somebody saw over the fence. A neighbour with a dreadful back is asking, very hopefully, for **a go on the healing hammock**.",
    "options": [
        {
            "label": "Talk them through it",
            "description": "Guide them into the roll, gently.",
            "critical_success": "Their back goes click, they stand up straight for the first time in years and weep on your shoulder.",
            "success": "They feel much better and bring round a pie.",
            "mild_success": "A small improvement and a nice chat.",
            "mild_failure": "They roll straight out onto the cushion.",
            "failure": "They're stuck upside down for an hour.",
            "critical_failure": "The hammock spins like a tin of paint and they're sick on your feet.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"health": 1},
            "conduct": "kind",
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Charge per flip",
            "description": "A wellness business is born.",
            "critical_success": "A queue forms and you take a very healthy sum before the sun sets.",
            "success": "A few paying customers and no injuries.",
            "mild_success": "One customer, who haggles.",
            "mild_failure": "They want to pay after it works, and it doesn't.",
            "failure": "A rope frays and you refund everyone.",
            "critical_failure": "The tree branch gives way and you're paying for someone's glasses.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Keep it to yourself",
            "description": "It's your hammock and your afternoon.",
            "critical_success": "You have the deepest nap of your life and wake feeling ten years younger.",
            "success": "A quiet, restorative hang.",
            "mild_success": "Nice, though you can feel them watching.",
            "mild_failure": "They sigh over the fence all afternoon.",
            "failure": "You fall out showing off.",
            "critical_failure": "The hammock dumps you on the table, right in front of them, with great satisfaction.",
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"health": "-S"},
            "conduct": "selfish",
            "standing": {"failure": {"neighbours": "-1"}},
        },
    ],
}
