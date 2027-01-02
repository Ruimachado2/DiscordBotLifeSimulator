# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_dare_armchair_racing [daredevils/after_dare_armchair_racing.py]: sew_her_a_new_cover on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_dare_armchair_racing, when "sew_her_a_new_cover" went badly.

EVENT = {
    "id": "then_dare_armchair_racing",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_dare_armchair_racing",
        "option": "sew_her_a_new_cover",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Duchess Goes Shopping",
    "description": "Your **new cover for The Duchess** did not work out. The woman in goggles has decided you'll put it right, and has driven the armchair to your door to take you fabric shopping.",
    "options": [
        {
            "label": "Ride along to the market",
            "description": "Hold on to the arms.",
            "critical_success": "You find a big roll of purple velvet for pennies. The Duchess has never looked grander and you're forgiven for life.",
            "success": "Good cloth, good ride. All is well.",
            "mild_success": "You get the cloth, and a bit seasick.",
            "mild_failure": "You choose a pattern she hates.",
            "failure": "The Duchess stops working and you push her home.",
            "critical_failure": "You reverse into a stall and have to pay for a lot of buttons.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -15},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Make patchwork from old clothes",
            "description": "Thrifty and heartfelt.",
            "critical_success": "Each patch has a story. The whole racing scene weeps and votes it the finest cover ever.",
            "success": "It's cheerful and it fits.",
            "mild_success": "One sleeve still dangles. She likes it.",
            "mild_failure": "It looks like a laundry basket.",
            "failure": "You sew in something you still needed.",
            "critical_failure": "The patches peel off at speed in front of everyone.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Pay for a professional",
            "description": "You know your limits.",
            "critical_success": "The upholsterer is a racing fan and does it at half price, with a cup holder for you.",
            "success": "A tidy job. The Duchess gleams.",
            "mild_success": "A plain job, but it stays on.",
            "mild_failure": "The upholsterer is booked until the season ends.",
            "failure": "It comes back in beige.",
            "critical_failure": "The bill is a shock and the cushions are lumpy.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "success": "-M",
                "mild_success": "-M",
                "failure": "-S",
                "critical_failure": "-L",
                "critical_success": "-S",
            },
        },
    ],
}
