# The best friend takes the new form far too well.

EVENT = {
    "id": "reaction_friend_new_form",
    "title": "They're Thrilled",
    "description": "Your best friend has heard. They've arrived with a banner, a scrapbook and questions about merchandise.",
    "reaction": "form",
    "followup_only": True,
    "forms": ["werewolf", "vampire", "zombie", "frog", "ghost", "robot"],
    "weight": 3,
    "conditions": {
        "flags": ["best_friend"],
        "form": ["werewolf", "vampire", "zombie", "frog", "ghost", "robot"],
    },
    "options": [
        {
            "label": "Let them enjoy it",
            "description": "Somebody should.",
            "critical_failure": "They try to become one too, with a fork.",
            "failure": "They put you on a tea towel without asking.",
            "mild_failure": "They ask to see it again. And again.",
            "mild_success": "A cheerful evening.",
            "success": "Nobody's ever been so pleased for you.",
            "critical_success": "Their joy is catching. You've never liked yourself more.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Ask them to calm down",
            "description": "It's been a day.",
            "critical_failure": "'I AM CALM,' they shout.",
            "failure": "They're very hurt, and very loud about it.",
            "mild_failure": "They whisper the questions instead.",
            "mild_success": "They put the banner away.",
            "success": "They make tea and just sit with you.",
            "critical_success": "They understand perfectly and say the one thing you needed to hear.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
    ],
}
