# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mutation_clinical_trial [mutations/clinical_trial.py]: ask_what_the_side_effects_are on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows mutation_clinical_trial, when "ask_what_the_side_effects_are" went badly.

EVENT = {
    "id": "after_mutation_clinical_trial",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "mutation_clinical_trial",
        "option": "ask_what_the_side_effects_are",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Side Effects You Haven't Got",
    "description": "You never swallowed anything at that lab cabin, but you have worried about the side effects ever since. Every itch is **surely the start of something**.",
    "options": [
        {
            "label": "See the doctor",
            "description": "Get it looked at",
            "critical_success": "You've never been healthier, says the doctor, and gives you some free advice that changes your life.",
            "success": "All clear. You walk out light as air.",
            "mild_success": "All clear, apart from being 'a bit of a worrier'.",
            "mild_failure": "The doctor looks up your itch in a very big book.",
            "failure": "You wait three hours and catch a cold in the waiting room.",
            "critical_failure": "The doctor has read the same leaflet and hides behind the desk.",
            "effects": {"health": "+M", "stress": "-M"},
            "failure_effects": {"stress": 20, "health": "-XS"},
        },
        {
            "label": "Keep a symptom diary",
            "description": "Science will settle it",
            "critical_success": "Your diary proves you're fine and is so thorough that a health magazine pays for it.",
            "success": "A week of notes shows nothing at all. Phew.",
            "mild_success": "Nothing to report, except a lot of sneezes on dusting day.",
            "mild_failure": "Writing 'itch' makes you itch.",
            "failure": "You invent four new symptoms.",
            "critical_failure": "You stay up for three nights watching your own elbow.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Take your mind off it",
            "description": "Brisk walk, loud singing",
            "critical_success": "You walk for miles, sleep very deeply and forget you had elbows to worry about.",
            "success": "Fresh air does wonders.",
            "mild_success": "You only check your neck for gills twice.",
            "mild_failure": "Every puddle looks tempting, and that worries you.",
            "failure": "You turn an ankle and think it's a side effect.",
            "critical_failure": "You pass the garden centre and the scientist waves, with a tray.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"fitness": 1},
        },
    ],
}
