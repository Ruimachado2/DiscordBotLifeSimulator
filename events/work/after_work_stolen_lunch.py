# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_stolen_lunch [work/stolen_lunch.py]: buy_a_tiny_padlock_for_your_tub on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows work_stolen_lunch, when "buy_a_tiny_padlock_for_your_tub" went badly.

EVENT = {
    "id": "after_work_stolen_lunch",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_stolen_lunch",
        "option": "buy_a_tiny_padlock_for_your_tub",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "The Tiny Locksmith",
    "description": "**The trouble with your tiny lunch padlock** has reached a man called Ozzie, who loves small locks. He's arrived with a roll of tools the size of toothpicks and an excited look in his eye.",
    "options": [
        {
            "label": "Let him have a go",
            "description": "At your padlock, not your lunch.",
            "critical_success": "Inside the lock mechanism he finds a tiny rare part, and he pays handsomely for it.",
            "success": "Click. He frees it and teaches you how.",
            "mild_success": "He opens it in three hours.",
            "mild_failure": "He breaks a toothpick and weeps.",
            "failure": "He locks something else by accident.",
            "critical_failure_effects": {"stress": 25},
            "critical_failure": "He padlocks your front door, very securely, and loses the key.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"health": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Race him to open it",
            "description": "You've had practice.",
            "critical_success": "You beat him with a hairgrip and the small-lock society gives you a cash prize.",
            "success": "You only just win, and shake hands.",
            "mild_success": "It's a tie.",
            "mild_failure": "You bend your only hairgrip.",
            "failure": "You pinch your finger in a lock the size of a pea.",
            "critical_failure": "Your finger's in the padlock until a fire officer arrives with tiny cutters.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Give him the padlock",
            "description": "Get rid of it.",
            "critical_success": "He's so delighted that he gives you an antique lunch tin worth far more.",
            "success": "He skips off, happy. So are you.",
            "mild_success": "He takes it and stays for tea.",
            "mild_failure": "He wants the story, in full.",
            "failure": "He brings his friends to hear it.",
            "critical_failure": "His whole society holds its annual meeting in your kitchen and eats your lunch.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
