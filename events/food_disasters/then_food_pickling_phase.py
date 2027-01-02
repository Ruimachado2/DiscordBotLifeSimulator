# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_food_pickling_phase [food_disasters/after_food_pickling_phase.py]: teach_him_to_pickle on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_food_pickling_phase, when "teach_him_to_pickle" went badly.

EVENT = {
    "id": "then_food_pickling_phase",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_food_pickling_phase",
        "option": "teach_him_to_pickle",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "His Own Recipe",
    "description": "The **pickling lesson** did not go smoothly, but the small man has not given up. He is back, holding one cloudy jar with both hands. 'My latest,' he says. 'Be honest.'",
    "options": [
        {
            "label": "Taste it and be honest",
            "description": "He did ask.",
            "critical_success": "It's awful, and you say why so kindly that he beams and calls you the only friend who ever has.",
            "success": "You give fair notes. He writes them down and thanks you.",
            "mild_success": "He takes it fairly well, after a moment behind the jar.",
            "mild_failure": "He argues with each point in turn.",
            "failure": "The taste stays with you until bedtime.",
            "critical_failure": "You're poorly all evening and he takes the silence as awe.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "conduct": "honest",
        },
        {
            "label": "Say it's wonderful",
            "description": "It costs nothing. Probably.",
            "critical_success": "He is so happy that he pays you a tutor's fee and skips home.",
            "success": "He glows. A small kindness, well placed.",
            "mild_success": "He believes you, mostly, and leaves the jar.",
            "mild_failure": "He asks you to finish it while he watches.",
            "failure": "He brings five more the next day.",
            "critical_failure": "He enters it at the fete under your recommendation, and it explodes on the judge.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Offer a second lesson",
            "description": "Start again from the salty water.",
            "critical_success": "Something clicks. His next jar is superb and he splits the proceeds with you.",
            "success": "A calmer lesson. He gets the salty water right.",
            "mild_success": "He gets half of it right and argues only about dill.",
            "mild_failure": "He knows better, having made one jar.",
            "failure": "Vinegar in the eye, yours.",
            "critical_failure": "He storms off with your best preserving pan.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
