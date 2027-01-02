# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_wasp_delivery [food_disasters/wasp_return.py]: ask_for_guard_duty on a win (in 3 to 9 days)
# May book:
#   food_wasp_on_trial [food_disasters/food_wasp_on_trial.py]: hold_a_proper_trial on a win (in 3 to 9 days)
# --- End of story links ---

# The Guard Has Made an Arrest

EVENT = {
    "id": "food_wasp_arrest",
    "title": "The Guard Has Made an Arrest",
    "description": "Your wasp guard has taken its duties seriously. They're holding a man with a sausage roll, who says he was only walking past. They await your ruling.",
    "after": {
        "event": "food_wasp_delivery",
        "option": "ask_for_guard_duty",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "once": True,
    "options": [
        {
            "label": "Let him go with an apology",
            "conduct": "kind",
            "description": "And perhaps a biscuit.",
            "critical_success": "He turns out to run a bakery and sends you a hamper and a cheque for the story.",
            "success": "He takes it very well, considering.",
            "mild_success": "He goes, without the sausage roll.",
            "mild_failure": "He wants it in writing.",
            "failure": "The guard refuses the order.",
            "critical_failure": "They arrest you for interfering.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Hold a proper trial",
            "description": "He should get a fair hearing.",
            "critical_success": "A fair hearing clears him, and the wasps are so impressed they make you a judge, with jam.",
            "success": "Not guilty. Everyone shakes what they can.",
            "mild_success": "Guilty of being nearby. He's let off.",
            "mild_failure": "The jury goes for lunch. His lunch.",
            "failure": "The clipboard finds an old case that goes against you.",
            "critical_failure": "A retrial is ordered and it's held in your hair.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Stand the guard down",
            "description": "They've done enough.",
            "critical_success": "They retire with honour and leave a tiny medal of something golden, which fetches a surprising price.",
            "success": "Salutes, and they're off.",
            "mild_success": "They go after handing over the prisoner and his paperwork.",
            "mild_failure": "One stays on, unofficially.",
            "failure": "They say you sacked them unfairly.",
            "critical_failure": "The branch votes to guard you from yourself.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-XS"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
