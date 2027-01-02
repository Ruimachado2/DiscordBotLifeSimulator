# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_neighbour_parking_cone [neighbours/after_neighbour_parking_cone.py]: sit_beside_him_with_your_own_chair on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_neighbour_parking_cone, when "sit_beside_him_with_your_own_chair" went badly.

EVENT = {
    "id": "then_neighbour_parking_cone",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_neighbour_parking_cone",
        "option": "sit_beside_him_with_your_own_chair",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Siege Goes On",
    "description": "Trying to wait your neighbour out did not go well. He's still in the road, and now he has **put up a small gazebo**, a sort of garden tent, over his chair.",
    "options": [
        {
            "label": "Call a truce",
            "description": "Be kind and give him the space",
            "critical_success": "He is so overcome that he takes everything down, insists on buying you dinner and swaps with you every other day.",
            "success": "He accepts and you both get your evenings back.",
            "mild_success": "He accepts, but keeps a cone to remember the good times.",
            "mild_failure": "He thinks it's a trick.",
            "failure": "He takes the space and your dignity.",
            "critical_failure": "He announces his victory with a horn, repeatedly.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Build a bigger camp",
            "description": "Two gazebos can play",
            "critical_success": "Your camp is so splendid that the whole road joins you, and he surrenders over a sausage.",
            "success": "A fine camp. He's clearly worried.",
            "mild_success": "Nobody moves, but there are snacks.",
            "mild_failure": "Your tent poles won't go in.",
            "failure": "It blows into his, and now you share one.",
            "critical_failure": "Yours takes off down the road and dents a parked van.",
            "effects": {"happiness": "+S", "fitness": "+XS"},
            "failure_effects": {"stress": 20},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Park round the corner",
            "description": "Be above all this",
            "critical_success": "The walk does you so much good that you never want the old space back, and he looks utterly lost without a rival.",
            "success": "A pleasant stroll and no more war.",
            "mild_success": "It's further than you thought.",
            "mild_failure": "It rains every time.",
            "failure": "You forget where round the corner was.",
            "critical_failure": "The corner has a man with a chair too.",
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
        },
    ],
}
