# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_food_kebab_oracle [food_disasters/after_food_kebab_oracle.py]: ask_what_his_problem_is on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_food_kebab_oracle, when "ask_what_his_problem_is" went badly.

EVENT = {
    "id": "then_food_kebab_oracle",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_food_kebab_oracle",
        "option": "ask_what_his_problem_is",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
    ],
    "title": "A Note Under the Door",
    "description": "You **asked the kebab man what his problem was** and it went badly. Tonight a greasy paper bag has been pushed under your door. Written on it in sauce is one word: SORRY. Or possibly SORREL.",
    "options": [
        {
            "label": "Go and make it up",
            "description": "Find the foggy van.",
            "critical_success": "He is waiting with two stools. You end the night as friends, with chips on the house for life.",
            "success": "A gruff handshake through the hatch and a very good kebab.",
            "mild_success": "He accepts your apology for his apology. It's complicated.",
            "mild_failure": "You find the fog but not the van.",
            "failure": "You say the wrong thing again and watch the hatch close.",
            "critical_failure": "You follow the fog into a car park and spend the night there.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Send back some sorrel",
            "description": "Just in case that's what he meant.",
            "critical_success": "It was. He has not had sorrel in years, and sends a feast that tastes of the best day of your life.",
            "success": "A green sauce appears on your step, and it's lovely.",
            "mild_success": "He uses it, sparingly, and says it'll do.",
            "mild_failure": "He meant sorry. He is baffled.",
            "failure": "The bag of sorrel comes back with a bite out of it.",
            "critical_failure": "It was nettles, not sorrel. The sauce tells your future: it itches.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-S"},
        },
        {
            "label": "Put the bag in the bin",
            "description": "It's late and it's only a bag.",
            "critical_success": "You sleep soundly and dream of nothing at all, which is a treat.",
            "success": "A quiet night. The fog rolls past without stopping.",
            "mild_success": "You get to sleep, after checking the window a few times.",
            "mild_failure": "The bag is back on your mat by morning.",
            "failure": "Your whole house smells of garlic until the weekend.",
            "critical_failure": "The van parks outside and sounds its horn till dawn, then till the next dawn, then all week. You have not slept at all.",
            "effects": {"stress": "-S", "health": "+S"},
            "failure_effects": {"stress": "+M"},
            "critical_failure_effects": {"stress": "=100"},
        },
    ],
}
