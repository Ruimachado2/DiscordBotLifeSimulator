EVENT = {
    "id": "town_feud_bake",
    "title": "The Rival Stalls",
    "description": (
        "{feud_a} and {feud_b} have set up competing cake stalls two feet apart. Each wants your custom."
    ),
    "conditions": {"town": {"feud": {"min": 1}}},
    "options": [
        {
            "label": "Buy from both",
            "description": "Fairness, and two cakes.",
            "critical_success": "Both cakes are superb and they're so pleased they share a flask.",
            "success": "Two good cakes and two happy stallholders.",
            "mild_success": "Two cakes, one of them good.",
            "mild_failure": "Each of them saw you buy from the other.",
            "failure": "One cake is mostly salt. Sabotage is suspected.",
            "critical_failure": "A cake fight breaks out and you are the middle of it.",
            "checks": {},
            "effects": {"happiness": "+S", "money": "-XS"},
            "failure_effects": {"happiness": "-S", "money": "-XS"},
            "standing": {"success": {"neighbours": "+1"}, "failure": {"neighbours": "-1"}},
        },
        {
            "label": "Judge them",
            "description": "Appoint yourself. Sit down with a fork.",
            "critical_success": "Your verdict is so wise that they ask you to judge everything.",
            "success": "You declare a draw and are believed.",
            "mild_success": "You declare a draw and are half believed.",
            "mild_failure": "You pick one. The other stares.",
            "failure": "Neither accepts your authority or returns your fork.",
            "critical_failure": "You're chased the length of the high street with a sponge.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
