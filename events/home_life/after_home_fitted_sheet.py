# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_fitted_sheet [home_life/fitted_sheet.py]: roll_it_up_and_shove_it_away on a loss (in 2 to 8 days)
# May book:
#   then_home_fitted_sheet [home_life/then_home_fitted_sheet.py]: open_it_and_face_the_sheet on a win (in 2 to 8 days)
# --- End of story links ---

# Follows home_fitted_sheet, when "roll_it_up_and_shove_it_away" went badly.

EVENT = {
    "id": "after_home_fitted_sheet",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_fitted_sheet",
        "option": "roll_it_up_and_shove_it_away",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Cupboard Fights Back",
    "description": "Shoving the balled-up fitted sheet into the cupboard has not paid off. This morning **the cupboard door is bulging** and something inside is creaking.",
    "options": [
        {
            "label": "Open it and face the sheet",
            "description": "Stand slightly to one side.",
            "critical_success": "You catch it mid-leap and fold it flawlessly. The cupboard sighs with relief.",
            "success": "A short scuffle, and the sheet is put away properly.",
            "mild_success": "You subdue it into a neat-ish sausage.",
            "mild_failure": "It gets you round the head.",
            "failure": "The whole cupboard empties itself on to you.",
            "critical_failure": "You end the day wedged in the cupboard with the sheet on the outside.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Put a bolt on it",
            "key": "fit_a_bolt",
            "description": "Keep it locked in.",
            "critical_success": "Your bolt is a marvel. Nothing has ever been so shut.",
            "success": "It holds, and you sleep easy.",
            "mild_success": "It holds, though the door breathes a bit.",
            "mild_failure": "The screws come out one by one overnight.",
            "failure": "You drill through your favourite towel.",
            "critical_failure": "The door comes off its hinges with the bolt still proudly locked.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": -120, "failure": "-S"},
        },
        {
            "label": "Put it on the bed",
            "description": "Give it a job.",
            "critical_success": "It goes on first time, all four corners, and you have the sleep of your life.",
            "success": "It's on. The war is over.",
            "mild_success": "Three corners go on. You call that a peace deal.",
            "mild_failure": "It pings off in the night.",
            "failure": "It rolls you up in itself at dawn.",
            "critical_failure": "It tears from end to end with a long, satisfied noise.",
            "effects": {"happiness": "+S", "health": "+S"},
            "failure_effects": {"stress": 15},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
