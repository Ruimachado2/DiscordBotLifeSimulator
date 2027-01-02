# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_clocktower_selfie [internet_fame/clocktower_selfie.py]: post_a_nice_picture_of_a_duck_instead on a loss (in 2 to 8 days)
# May book:
#   then_net_clocktower_selfie [internet_fame/then_net_clocktower_selfie.py]: offer_a_peace_offering on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows net_clocktower_selfie, when "post_a_nice_picture_of_a_duck_instead" went badly.

EVENT = {
    "id": "after_net_clocktower_selfie",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_clocktower_selfie",
        "option": "post_a_nice_picture_of_a_duck_instead",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Duck's Terms",
    "description": "Your duck photo did not go smoothly, because the duck was not at all pleased. It has now turned up outside, clearly expecting **a second photo, done its way**.",
    "options": [
        {
            "label": "Do it properly",
            "description": "Good light and its best side.",
            "critical_success": "The portrait is magnificent. The duck is moved, and the picture wins a prize.",
            "success": "The duck approves the shot and lets you post it.",
            "mild_success": "It approves one of four hundred.",
            "mild_failure": "It dislikes its beak in all of them.",
            "failure": "It bites the camera end of the phone.",
            "critical_failure": "The duck insists on the high wall, for the light. You step back to fit it all in, and there is no more wall. The duck asks to see the picture.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
            "deadly": "Reversed off a high wall by a duck who wanted their good side",
        },
        {
            "label": "Offer a peace gift",
            "key": "offer_a_peace_offering",
            "description": "Peas, and plenty of them.",
            "critical_success": "You are friends for life. It poses with you and the pair of you are adored.",
            "success": "It accepts the peas and the matter is settled.",
            "mild_success": "It accepts the peas and keeps one eye on you.",
            "mild_failure": "It wanted sweetcorn.",
            "failure": "It brings friends, all of whom want peas.",
            "critical_failure": "It eats the peas, then bites you anyway.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"health": -15},
            "conduct": "kind",
        },
        {
            "label": "Photograph a pigeon instead",
            "description": "Other birds exist.",
            "critical_success": "The pigeon is a natural. The internet falls in love and the duck is forgotten.",
            "success": "A cheerful shot, plenty of likes and no bites.",
            "mild_success": "The pigeon is fine. Just fine.",
            "mild_failure": "The duck walks into every frame.",
            "failure": "The pigeon flies off with your chip.",
            "critical_failure": "The duck and pigeon join forces, and you are chased down the high street.",
            "effects": {"happiness": "+S", "fitness": "+S"},
            "failure_effects": {"stress": 15},
        },
    ],
}
