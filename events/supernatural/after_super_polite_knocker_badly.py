# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_polite_knocker [supernatural/super_polite_knocker.py]: say_come_in on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows super_polite_knocker, when "say_come_in" went badly.

EVENT = {
    "id": "after_super_polite_knocker_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_polite_knocker",
        "option": "say_come_in",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Mat Is Sorry",
    "description": "Saying 'come in' did nothing to calm things down, and **the good manners seem to be spreading**. This morning your doormat apologised when you stepped on it.\n\nThe kettle has just begged your pardon.",
    "options": [
        {
            "label": "Apologise back",
            "description": "Fight politeness with politeness.",
            "critical_success": "You say sorry far more than any of them. They're so moved that everything goes blissfully quiet, with a thank-you card.",
            "success": "After a polite struggle, the mat gives way.",
            "mild_success": "It's a draw. You're both very sorry.",
            "mild_failure": "You're still saying 'no, after you' to the kettle at midnight.",
            "failure": "You catch it properly and say sorry to a lamp post in public.",
            "critical_failure": "You can't stop. Strangers move away as you apologise for the weather.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Be firmly rude",
            "description": "Somebody has to say 'oh, shush'.",
            "critical_success": "It works at once, and you feel a new confidence that carries you through the week.",
            "success": "The mat takes the hint.",
            "mild_success": "It goes quiet, in a wounded way.",
            "mild_failure": "Everything apologises for having upset you.",
            "failure": "You feel so guilty that you buy the mat a present.",
            "critical_failure": "Three soft knocks come from inside every cupboard, to say how dreadfully sorry they are.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-M", "stress": "+S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Get a new doormat",
            "description": "A rough, plain-spoken one.",
            "critical_success": "The new mat says nothing at all, and the whole house takes its example. It was on sale, and there was a coin under it.",
            "success": "Silence, and clean shoes.",
            "mild_success": "The new mat only clears its throat.",
            "mild_failure": "It's apologising by Thursday.",
            "failure": "The old mat is so hurt that you hear it sniffing in the bin.",
            "critical_failure": "The two mats get on, and hold long apologetic conversations across the hall all night.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 15, "happiness": "-S"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
    ],
}
