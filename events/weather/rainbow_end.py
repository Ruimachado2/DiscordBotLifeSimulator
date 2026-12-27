# The End of the Rainbow

EVENT = {
    "id": "wx_rainbow_end",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The End of the Rainbow",
    "description": "A rainbow has come down behind the bus depot, and you can see exactly where it ends: in a skip. It's humming.",
    "options": [
        {
            "label": "Climb into the skip",
            "description": "Gold is gold.",
            "critical_success": "Under a mattress is a pot of real gold coins, and nobody to say whose.",
            "success": "You find a small, honest stash of coins and a very good lamp.",
            "mild_success": "You find one coin and a smell.",
            "mild_failure": "You find only the bottom of the skip.",
            "failure": "The skip is collected with you in it.",
            "critical_failure": "A small furious man in green takes your wallet and your shoes as a fair exchange.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+XXL",
                "success": "+M",
                "mild_success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
        {
            "label": "Bathe in the colours",
            "description": "Just stand in it.",
            "critical_success": "You step out faintly violet and full of ideas that won't stop for a week.",
            "success": "A warm, tingling feeling, like being praised.",
            "mild_success": "You turn slightly orange.",
            "mild_failure": "It moves every time you do.",
            "failure": "It turns off. Just like that.",
            "critical_failure": "You come out in all seven colours, in stripes, on a day with photographs.",
            "difficulty": "easy",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "critical_success_sets": {
                "flags": ["mood_inspired"],
            },
            "critical_failure_sets": {
                "flags": ["mood_humiliated"],
            },
        },
        {
            "label": "Tell the council",
            "description": "It's probably theirs.",
            "critical_success": "They make you Honorary Officer for Spectral Matters, with a small allowance.",
            "success": "They cone it off and thank you properly.",
            "mild_success": "They say to fill in a form when it next appears.",
            "mild_failure": "You queue until it fades.",
            "failure": "They accuse you of putting it there.",
            "critical_failure": "You're now responsible for it, including the cost of its removal.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "rep": {
                    "council": "+1",
                },
            },
        },
    ],
}
