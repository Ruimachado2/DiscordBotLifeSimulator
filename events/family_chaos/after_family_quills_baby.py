# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_quills_baby [family_chaos/quills_baby.py]: knit_armour_for_the_whole_family on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows family_quills_baby, when "knit_armour_for_the_whole_family" went badly.

EVENT = {
    "id": "after_family_quills_baby",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "family_quills_baby",
        "option": "knit_armour_for_the_whole_family",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"children": {"min": 1}, "flags": ["mut_quills"]},
    "title": "The Jumper Incident",
    "description": "Your **quill-proof knitting** did not go to plan. The unfinished jumper is still in the basket, with quills sticking out of it, and there's a family photo booked at the weekend.",
    "options": [
        {
            "label": "Buy something padded",
            "description": "Give up and go to the shops.",
            "critical_success": "You find quilted jackets in the sale, and the photo is the best one you've ever had.",
            "success": "Everyone's cosy and nobody gets poked.",
            "mild_success": "The jackets are orange, but they work.",
            "mild_failure": "The only size left fits nobody.",
            "failure": "One sneeze and the stuffing is everywhere.",
            "critical_failure": "You're charged for every coat you try on and puncture.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-M",
                "mild_success": "-S",
                "success": "-S",
                "critical_success": "-XS",
            },
        },
        {
            "label": "Take a knitting class",
            "description": "Do it properly this time.",
            "critical_success": "Your teacher is so impressed by your quill-proof stitch that she sells the pattern and splits the money.",
            "success": "You finish a whole jumper with two matching sleeves.",
            "mild_success": "You finish a scarf. It's a start.",
            "mild_failure": "You drop more stitches than you knit.",
            "failure": "Your needles and your quills get confused.",
            "critical_failure": "You skewer the class wool supply and pay for it.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Take the photo as you are",
            "description": "Quills out and proud.",
            "critical_success": "It's glorious. Everyone laughing, every quill shining, and the photographer puts it in the window.",
            "success": "A spiky, happy, honest family picture.",
            "mild_success": "A nice photo from a safe distance.",
            "mild_failure": "Someone's hidden behind a cushion.",
            "failure": "The photographer flinches in every frame.",
            "critical_failure": "The backdrop is shredded and it's added to your bill.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 15},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
