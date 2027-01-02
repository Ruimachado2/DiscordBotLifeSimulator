# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   tech_password_guru [gadgets/password_guru.py]: make_up_a_long_one on a win (in 2 days)
# --- End of story links ---

# Prove You're You

EVENT = {
    "id": "tech_prove_youre_you",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Prove You're You",
    "description": (
        "You've forgotten a password. The website wants a new one with a capital, a number, a "
        "symbol, a vegetable and no regrets."
    ),
    "options": [
        {
            "key": "make_up_a_long_one",
            "label": "Make up a very long one",
            "description": "Thirty words and a turnip.",
            "critical_success": "The website calls it the strongest password it has ever seen and asks to frame it. You remember every word.",
            "success": "Accepted. It's long, it's magnificent and it's all in your head.",
            "mild_success": "Accepted, once you've taken out the second turnip.",
            "mild_failure": "Too long. The website needs a sit down.",
            "failure": "You forget it before you've finished typing it.",
            "critical_failure": "You type it wrong three times and the account is locked until the next century.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Use 'password' again",
            "description": "With a 1 on the end. Very cunning.",
            "critical_success": "It's so obvious that no crook would dare try it. Somehow you're the safest person online.",
            "success": "It goes through. You tell nobody.",
            "mild_success": "It goes through with a warning and a small sigh.",
            "mild_failure": "You've used that one before. And the one before that.",
            "failure": "Someone else logs in and orders forty garden gnomes.",
            "critical_failure": "Someone else logs in and orders a jacuzzi.",
            "money_lost": {"failure": "-S", "critical_failure": -240},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
        {
            "label": "Answer the security questions",
            "description": "Who were you at seven?",
            "critical_success": "You remember your first teacher, your first street and where you left a savings book. It's still there.",
            "success": "You get all three right and feel a warm glow about your childhood.",
            "mild_success": "Two out of three. It lets you off.",
            "mild_failure": "Your favourite biscuit has changed since then, and it won't hear of it.",
            "failure": "It decides you're only pretending to be you, and makes a good case.",
            "critical_failure": "By the end you're no longer sure you're you.",
            "money_gained": {"critical_success": "+S"},
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+S"},
            "failure_sets": {"flags": ["mood_paranoid"]},
        },
    ],
}
