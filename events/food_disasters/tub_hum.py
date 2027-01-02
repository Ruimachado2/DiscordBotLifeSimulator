# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_freezer_mystery_tub [food_disasters/freezer_mystery_tub.py]: put_it_back_and_say_nothing on a loss (in 2 to 6 days)
# --- End of story links ---

# Putting it back didn't stop the hum.

EVENT = {
    "id": "tub_hum",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "food_freezer_mystery_tub",
        "option": "put_it_back_and_say_nothing",
        "in_days": [2, 6],
        "outcome": "loss",
    },
    "title": "Still Humming",
    "description": "The tub at the back of your freezer is **still humming**, and it has learnt a second song. The frost on it has made an arrow, pointing at you.",
    "options": [
        {
            "label": "Thaw it properly this time",
            "description": "Face it.",
            "critical_success": "It was a music box somebody froze by mistake, stuffed with old notes. The good sort of notes.",
            "success": "It was a toy, humming. Problem solved.",
            "mild_success": "It stops, mostly.",
            "mild_failure": "It hums louder, warm.",
            "failure": "It leaks tunefully everywhere.",
            "critical_failure": "It climbs out.",
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L"},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Hum along",
            "description": "Make friends.",
            "critical_success": "You find the harmony. It goes quiet and leaves a coin in the ice tray every morning for a week.",
            "success": "It seems pleased.",
            "mild_success": "It settles.",
            "mild_failure": "It wants you to do it nightly.",
            "failure": "You can't stop humming at home, at the shops, anywhere.",
            "critical_failure": "It changes key and takes your voice with it.",
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Throw the freezer out",
            "description": "All of it.",
            "critical_success": "The scrap man finds it's an antique and pays handsomely.",
            "success": "Gone. Silence.",
            "mild_success": "Gone, apart from faint humming at dusk.",
            "mild_failure": "You hurt your back.",
            "failure": "The freezer comes back on the lorry.",
            "critical_failure": "It hums in the front garden and the street complains.",
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-M", "critical_failure": "-M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "effects": {"stress": "-M"},
            "failure_effects": {"health": -15},
        },
    ],
}
