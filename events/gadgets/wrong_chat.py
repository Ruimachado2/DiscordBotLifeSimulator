# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   tech_derek_loaf [gadgets/derek_loaf.py]: stand_by_every_word on a big win (in 2 to 6 days)
# --- End of story links ---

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
            "critical_failure_effects": {"social": -30, "stress": 20},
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
            "critical_failure_effects": {"social": -35},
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
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "tech_prove_youre_you",
                                "option": "use_password_again",
                                "outcome": "failure",
                            }
                        ]
                    },
                    "success": "They buy it at once. Everyone remembers the forty garden gnomes.",
                    "failure": "'Still using password1, are we?' says someone, politely. Which is worse.",
                },
            ],
        },
        {
            "label": "Offer him a lesson",
            "description": "You do know your way round a loaf.",
            "critical_success": "His next banana bread is the talk of the county. He tells everyone who taught him.",
            "success": "Derek turns out a moist, glorious loaf and forgives all.",
            "mild_success": "He takes notes and ignores the important one.",
            "mild_failure": "He says he's been baking since before you were born.",
            "failure": "You correct his mashing. He leaves the chat.",
            "critical_failure": "He sets your tea towel alight and blames your method. You buy a new one.",
            "money_lost": {"critical_failure": "-XS"},
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "conditions": {"experiences": ["master_baker"]},
        },
    ],
}
