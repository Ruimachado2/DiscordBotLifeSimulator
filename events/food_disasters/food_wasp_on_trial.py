# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_wasp_arrest [food_disasters/wasp_arrest.py]: hold_a_proper_trial on a win (in 3 to 9 days)
# --- End of story links ---

# Follows giving the man with the sausage roll a proper trial.

EVENT = {
    "id": "food_wasp_on_trial",
    "title": "One of Their Own",
    "description": "Since your trial of the man with the sausage roll, the wasps have been very keen on due process. They have brought you a second case. The accused is a wasp, and the charge is being in the jam.",
    "after": {
        "event": "food_wasp_arrest",
        "option": "hold_a_proper_trial",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "once": True,
    "options": [
        {
            "label": "Weigh the evidence",
            "description": "Six tiny sticky footprints.",
            "critical_success": "You prove the footprints are the wrong size. The real culprit confesses and the branch presents you with a comb of something superb.",
            "success": "A careful verdict. Even the accused buzzes politely.",
            "mild_success": "Guilty, but only of paddling.",
            "mild_failure": "The evidence is jam and you have got it on everything.",
            "failure": "You count the legs wrong and the whole case collapses.",
            "critical_failure": "You swat at an exhibit, in court. There is a very loud silence.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Sentence them to washing up",
            "description": "Make up for it by helping.",
            "critical_success": "The whole branch pitches in and your kitchen has never been so clean.",
            "success": "One plate, very thoroughly. Justice is done.",
            "mild_success": "The wasp does a teaspoon and calls it a day.",
            "mild_failure": "The wasp appeals.",
            "failure": "The union says washing up is not in the agreement.",
            "critical_failure": "They walk out, and take the washing-up liquid.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Say you have stopped being a judge",
            "key": "say_you_re_off_the_bench",
            "description": "Jam is a personal matter.",
            "critical_success": "They accept your retirement with a guard of honour and a very small clock.",
            "success": "The court rises, and then flies away.",
            "mild_success": "They leave the accused on your sill to think.",
            "mild_failure": "They adjourn to your sleeve.",
            "failure": "They hold the trial anyway, in your hair.",
            "critical_failure": "You are now the accused.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-XS"},
            "critical_failure_effects": {"stress": 35},
        },
    ],
}
