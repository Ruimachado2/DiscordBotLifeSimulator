# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   radio_empty_dishes [local_radio/empty_dishes.py]: hold_a_second_street_supper on a win (in 20 to 35 days)
# --- End of story links ---

# Follows holding a second street supper with the returned dishes.

EVENT = {
    "id": "radio_supper_tradition",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Is There To Be a Third Supper?",
    "description": "Puddle FM has heard about your street suppers and read out the date of the next one. You had not set a date. Chairs are already arriving.",
    "after": {
        "event": "radio_empty_dishes",
        "option": "hold_a_second_street_supper",
        "outcome": "win",
        "in_days": [20, 35],
    },
    "once": True,
    "options": [
        {
            "label": "Make it official",
            "description": "Tables down the middle of the road.",
            "critical_success": "It's the best night of the year and a passing coach party pays to join in.",
            "success": "The whole street sits down together, and there is trifle.",
            "mild_success": "A good turnout and too few forks.",
            "mild_failure": "Half the chairs belong to nobody.",
            "failure": "It rains on the gravy.",
            "critical_failure": "The road is still full of tables at rush hour and you're blamed.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Give an interview about it",
            "description": "Speak for supper.",
            "critical_success": "You're so moving that listeners send in puddings.",
            "success": "A charming few minutes on the air.",
            "mild_success": "You mostly talk about coleslaw.",
            "mild_failure": "You forget the date.",
            "failure": "You give out the wrong house number.",
            "critical_failure": "You give out your own, to the whole town.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Say it was never a tradition",
            "description": "Send the chairs home.",
            "critical_success": "They're so sorry to have assumed that each leaves a pie.",
            "success": "The chairs go home quietly.",
            "mild_success": "One chair stays.",
            "mild_failure": "They hold it on the pavement outside yours.",
            "failure": "They hold it without you, loudly.",
            "critical_failure": "They hold it in your front garden.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
