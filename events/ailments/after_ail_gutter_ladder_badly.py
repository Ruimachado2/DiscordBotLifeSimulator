# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ail_gutter_ladder [ailments/gutter_ladder.py]: go_up_the_ladder on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows ail_gutter_ladder, when "go_up_the_ladder" went badly.

EVENT = {
    "id": "after_ail_gutter_ladder_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ail_gutter_ladder",
        "option": "go_up_the_ladder",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Fear of Rungs",
    "description": "Ever since your trip up that ladder went wrong, **anything with rungs** has made your knees go odd. Today you found yourself crossing the road to avoid a window cleaner.",
    "options": [
        {
            "label": "Climb it off, one rung a day",
            "description": "Start with a kitchen step",
            "critical_success": "By teatime you're on top of the steps, singing. The fear has gone, and you've dusted the pelmets.",
            "success": "Three rungs up and calm. That's plenty.",
            "mild_success": "You manage one rung and stand on it proudly for a long time.",
            "mild_failure": "You get one foot up and then remember everything.",
            "failure": "You wobble off the bottom step and turn your ankle.",
            "critical_failure": "The step folds with you on it, and takes a shelf of mugs on the way down.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S", "health": "-S"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Mend the old ladder",
            "description": "Better string, or real screws",
            "critical_success": "You mend it so well that it's the finest ladder on the road. You feel you've beaten it.",
            "success": "New rung, proper screws. It stands there looking respectful.",
            "mild_success": "The rung holds. Another one now looks thoughtful.",
            "mild_failure": "You glue your sleeve to the ladder.",
            "failure": "You hit your thumb with the hammer and blame the ladder.",
            "critical_failure": "The ladder falls on the mender, which is you.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Stay firmly on the ground",
            "description": "Get a long pole instead",
            "critical_success": "Your long pole with a trowel taped to it does every high job there is. People ask to borrow it.",
            "success": "The pole does the trick. Your feet never leave the earth.",
            "mild_success": "It works, slowly, and mostly drips down your arm.",
            "mild_failure": "The trowel falls off and you have to duck.",
            "failure": "The pole pokes a window. The window objects.",
            "critical_failure": "You swing round with the pole and clear every ornament off the sill.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
    ],
}
