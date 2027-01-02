# Two Flasks, One Bench

EVENT = {
    "id": "town_pals_quiet",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Two Flasks, One Bench",
    "description": "{pal_a} and {pal_b} are sitting on a bench, saying nothing at all and very happy about it. There's just room for you on the end.",
    "conditions": {"town": {"pal": {"min": 1}}},
    "options": [
        {
            "label": "Sit with them",
            "description": "Say nothing back.",
            "critical_success": "It's the most restful afternoon of your life. You all agree on this without a word.",
            "success": "A lovely, quiet hour.",
            "mild_success": "A quiet half hour, until somebody unwraps a sweet.",
            "mild_failure": "The end of the bench is wet.",
            "failure": "You talk. You can't stop talking. They leave.",
            "critical_failure": "The bench gives way at your end, then theirs.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["quirk_that_week"]},
                    "success": "You breathe slowly and sit. A lovely, quiet hour, and you're rather good at it.",
                }
            ],
        },
        {
            "label": "Ask their secret",
            "description": "How does one get a friend like that?",
            "critical_success": "They tell you, and it's so wise that you write it inside your hat.",
            "success": "They tap their flasks, as if that explains it, and share.",
            "mild_success": "They shrug and pour you a half cup.",
            "mild_failure": "They give you the sort of look reserved for people who talk on benches.",
            "failure": "They move to another bench.",
            "critical_failure": "You're told off at length for talking on the quietest bench in town.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "intelligence": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Walk on by",
            "description": "Leave them to it.",
            "critical_success": "You walk on and find a few coins in the grass. Friendship isn't everything.",
            "success": "You give a nod and get two back.",
            "mild_success": "You give a nod and get one back.",
            "mild_failure": "You feel oddly left out.",
            "failure": "You trip just as you pass, breaking the silence for good.",
            "critical_failure": "You walk into the bin while admiring how quiet they are.",
            "effects": {"fitness": "+XS", "stress": "-XS"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
