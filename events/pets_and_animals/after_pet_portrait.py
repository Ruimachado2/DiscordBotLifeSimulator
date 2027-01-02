# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_portrait [pets_and_animals/pet_portrait.py]: paint_from_life on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows pet_portrait, when "paint_from_life" went badly.

EVENT = {
    "id": "after_pet_portrait",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "pet_portrait",
        "option": "paint_from_life",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "conditions": {"pets": {"min": 1}},
    "title": "A Bold New Voice in Art",
    "description": "Your pet portrait was not what you'd call a likeness. But the Little Bracing Art Society has heard about it, and they think you're **a daring modern painter**.",
    "options": [
        {
            "label": "Play the mysterious artist",
            "description": "Black jumper, long silences",
            "critical_success": "You say 'what IS a nose?' and a collector buys three blank canvases on the spot.",
            "success": "They're enthralled. You sell the picture.",
            "mild_success": "They like you, but want to see more legs.",
            "mild_failure": "You run out of mysterious things to say.",
            "failure": "Someone asks which school you trained at and you name your primary.",
            "critical_failure": "They ask for a live demonstration and you paint the chairman.",
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "mild_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Join their classes",
            "description": "Learn to paint a leg",
            "critical_success": "You improve so fast that your next portrait really does look like something, and it sells.",
            "success": "Good lessons and pleasant company.",
            "mild_success": "You master bananas.",
            "mild_failure": "The teacher asks you to stop painting everything Italian.",
            "failure": "You drink the paint water.",
            "critical_failure": "You knock the easels down like dominoes.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Tell them it was a mistake",
            "description": "It's best to be honest",
            "critical_success": "They say all the great painters began that way, and give you a year's supply of paint.",
            "success": "They're kind about it and there's cake.",
            "mild_success": "They nod, but still hang it by the toilets.",
            "mild_failure": "They think that's part of the act.",
            "failure": "They're cross to have been excited.",
            "critical_failure": "The newsletter prints it under 'Local Fraud'.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "honest",
        },
    ],
}
