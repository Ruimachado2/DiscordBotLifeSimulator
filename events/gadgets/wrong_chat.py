# Sent to Everyone

EVENT = {
    "id": "tech_wrong_chat",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Sent to Everyone",
    "description": (
        "You've just sent a long, honest message about Derek's banana bread to a group chat. "
        "Derek is in the group chat. Derek is typing."
    ),
    "options": [
        {
            "label": "Delete it, fast",
            "description": "Thumbs, don't fail me.",
            "critical_success": "Gone before a single tick turns blue. You've never moved so quickly, and Derek was only posting a photo of a cloud.",
            "success": "Deleted in time. Derek asks what it said and you say 'nothing' with conviction.",
            "mild_success": "Deleted, but one person saw. They'll keep quiet for now.",
            "mild_failure": "You delete it for yourself only.",
            "failure": "Three people have already taken screenshots.",
            "critical_failure": "You delete it and then, somehow, send it again with a heart on the end.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-M", "stress": "+M"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Stand by every word",
            "description": "It was very dry.",
            "critical_success": "Others confess they thought so too. Derek thanks you, changes recipe and becomes a baking sensation.",
            "success": "A shocked silence, then a row of thumbs up. You're the voice of the people.",
            "mild_success": "Derek sends 'noted'. It could be worse.",
            "mild_failure": "Derek posts the recipe, pointedly, with your name on it.",
            "failure": "The group splits. You are in the smaller half.",
            "critical_failure": "You're removed from the chat, then from the other chat, then from the rota.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L"},
            "failure_effects": {"social": "-L"},
        },
        {
            "label": "Claim you were hacked",
            "description": "A classic.",
            "critical_success": "Derek rallies round, sends you a whole loaf and some advice about security.",
            "success": "They buy it. You even get sympathy.",
            "mild_success": "They mostly buy it.",
            "mild_failure": "Someone asks why a hacker would know about the sultanas.",
            "failure": "Nobody believes you, and they're polite about it, which is worse.",
            "critical_failure": "Derek reports the hack to the police and you have to give a statement.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S"},
        },
    ],
}
