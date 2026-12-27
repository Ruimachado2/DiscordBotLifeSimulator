# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_lighthouse_stairs [fitness/lighthouse_stairs.py]: sprint_up_for_the_record on a big win (in 2 to 10 days)
# --- End of story links ---

# The Cat Objects

EVENT = {
    "id": "fitness_lighthouse_cat",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "title": "The Cat Wants It Again",
    "description": "The lighthouse keeper's cat, whose stair record you have been troubling, is sitting on your doormat. It looks at you, then towards the headland.",
    "followup_only": True,
    "after": {
        "event": "fitness_lighthouse_stairs",
        "option": "sprint_up_for_the_record",
        "outcome": "big_win",
        "in_days": [2, 10],
    },
    "options": [
        {
            "label": "Race it up all 412",
            "description": "Step by step.",
            "critical_success": "You reach the top first. The cat considers you at length, then sits on your feet, the highest honour it has.",
            "success": "A photo finish, and yours is the longer leg. The keeper chalks your name up.",
            "mild_success": "You arrive together and it pretends it wasn't trying.",
            "mild_failure": "It goes between your ankles at step 200.",
            "failure": "It's waiting at the top, washing itself.",
            "critical_failure": "You miss a step and go down more of them than you came up.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Bring it a fish",
            "description": "Diplomacy.",
            "critical_success": "It accepts the fish, retires from competition and moves your name above its own with one paw.",
            "success": "A truce, sealed in mackerel.",
            "mild_success": "It takes the fish and reserves its position.",
            "mild_failure": "It takes the fish and still looks at the headland.",
            "failure": "Wrong fish.",
            "critical_failure": "Every cat on the headland now comes to your doormat.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Shut the door gently",
            "description": "You have nothing to prove.",
            "critical_success": "It respects a champion who knows when to stop, and leaves a feather.",
            "success": "It goes home after an hour.",
            "mild_success": "It goes home, slowly, looking back.",
            "mild_failure": "It gets in through the window.",
            "failure": "It sleeps on your clean washing.",
            "critical_failure": "It yowls the whole night and the street takes its side.",
            "difficulty": "easy",
            "effects": {"stress": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
