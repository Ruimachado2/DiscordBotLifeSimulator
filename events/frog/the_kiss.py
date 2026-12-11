# True Love's Kiss

EVENT = {
    "id": "frog_the_kiss",
    "forms": ["frog"],
    "weight": 2,
    "title": "True Love's Kiss",
    "description": (
        "Everyone knows the rules: a frog who gets kissed turns back into "
        "a person. The trouble is persuading someone to kiss a frog.\n\n"
        "You hop to the edge of the pond and practise your most kissable "
        "face. It looks exactly like your normal face. You are a frog."
    ),
    "options": [
        {
            "label": "Hop home to your partner",
            "description": "They love you. Warts and all.",
            "success": "Your partner doesn't hesitate. One kiss, a puff of green smoke, and you're you again. They say you taste of pond.",
            "failure": "Your partner kisses you but sneezes at the last second. You're still a frog. They promise to try again.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "conditions": {"partner": ["dating", "married"]},
            "effects": {"happiness": "+L", "social": "+M"},
            "sets": {"form": "human"}
        },
        {
            "label": "Wait by the castle for royalty",
            "description": "It's how it works in the stories.",
            "success": "A visiting royal sees you, sighs 'oh, not again', and kisses you out of a sense of duty. You're human. They want a selfie.",
            "failure": "The royal family is on holiday. A tourist bus parks on your foot.",
            "checks": {"happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": "-S"},
            "sets": {"form": "human"}
        },
        {
            "label": "Advertise online",
            "description": "'Frog seeks kiss. GSOH. Own pond.'",
            "success": "A biology student answers. It's the strangest date of their life, but it works. You're human, and you're both very embarrassed.",
            "failure": "You get 4,000 replies, all from other frogs.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"form": "human"}
        },
        {
            "label": "Find the witch and say sorry",
            "description": "Maybe she'll reverse it.",
            "success": "She accepts the apology and turns you back, then reminds you about the parking. You'll never forget the parking.",
            "failure": "She's out. You leave an apology note. Writing with your tongue is hard and the note is mostly slime.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+M"},
            "sets": {"form": "human"}
        }
    ]
}
