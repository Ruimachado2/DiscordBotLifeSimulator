# One Sock Short

EVENT = {
    "id": "date_launderette_sock",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "partner": "single",
    },
    "weight": 3,
    "title": "One Sock Short",
    "description": "The launderette is warm and nearly empty. A stranger holds up a single striped sock and asks, very seriously, whether it is yours.",
    "options": [
        {
            "label": "Just say yes",
            "key": "say_yes_whatever",
            "description": "It is not your sock.",
            "conduct": "shifty",
            "critical_success": "You wear the sock to the first date and confess over pudding. They laugh until they cry, and you're definitely a couple.",
            "success": "They know it isn't yours, because it's theirs. They ask you out because you're so bold, and you're seeing each other now.",
            "mild_success": "They see through it at once, but agree to a coffee. The coffee becomes a habit, and so do you.",
            "mild_failure": "The sock turns out to be an old man's. He would like it back, and the stranger leaves while you explain.",
            "failure": "The stranger checks the name label. It says Gordon. You are not Gordon.",
            "critical_failure": "The stranger thinks you steal socks for a living and moves to a different launderette.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Offer to help look",
            "description": "Every good romance starts with a tumble dryer.",
            "critical_success": "You find the sock, a lucky button and their name on a loyalty card. They call you a genius and you start seeing each other that night.",
            "success": "You find the other sock inside a duvet cover. They're so pleased that dinner follows, and then another dinner.",
            "mild_success": "You don't find it, but you search for a full cycle together and agree to search again on Friday. It's a date.",
            "mild_failure": "You search the wrong machine and get a stranger's long underwear. The moment passes.",
            "failure": "You climb halfway into a dryer. They leave before you climb out.",
            "critical_failure": "The dryer starts with your sleeve in it. They call the manager and are never seen again.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Fold your washing in silence",
            "description": "Mysterious. Tidy.",
            "critical_success": "Your folding is so good that three people ask for lessons. You go home very proud.",
            "success": "Everything folds flat and square. It is a deeply peaceful evening.",
            "mild_success": "The towels are perfect. The fitted sheet is a ball, as usual.",
            "mild_failure": "You fold until closing time and still go home with a pile.",
            "failure": "A pair of your pants falls on the floor in front of everyone.",
            "critical_failure": "You take home the stranger's washing by mistake and have to take it all back.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Suggest a sock of your own",
            "description": "Swap. Very romantic.",
            "critical_success": "You swap one sock each. They keep yours in their coat pocket, and you're a couple from that very minute.",
            "success": "They accept the trade with great dignity. You meet again over chips, and you're a couple.",
            "mild_success": "They swap, then ask for it back, then ask you to dinner to discuss it. That counts.",
            "mild_failure": "They say it's a bit much for a Tuesday.",
            "failure": "They say no, loudly, and the whole launderette looks round.",
            "critical_failure": "Your sock has a hole in the heel you could post a letter through.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+L",
            },
            "difficulty": "hard",
            "checks": {
                "social": 1,
                "happiness": 1,
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
    ],
}
