# The Spare Table

EVENT = {
    "id": "wed_singles_table",
    "stages": ["adult", "senior"],
    "conditions": {
        "partner": "single",
    },
    "weight": 3,
    "title": "The Spare Table",
    "description": "You've been seated at the table for people who came alone. A card in the middle says 'Mingle!' with a suspicious number of exclamation marks.",
    "options": [
        {
            "label": "Start a game",
            "description": "Salt cellar football.",
            "critical_success": "The table becomes the best in the room. The goalkeeper opposite asks you out, and you never do sit alone at a wedding again.",
            "success": "You win on penalties, and your opponent suggests a rematch over dinner. You're now an item.",
            "mild_success": "The game is abandoned after the gravy incident, but you and the referee start seeing each other.",
            "mild_failure": "Everyone else gets their phone out.",
            "failure": "The salt cellar goes into the top table's soup.",
            "critical_failure": "You flick a whole salt and pepper set into the bride's aunt.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Ask the person next to you about themselves",
            "description": "And then listen.",
            "critical_success": "Nobody has listened to them properly in years. They can't stop smiling, and soon neither can you. You're together.",
            "success": "They have a marvellous story about a canal. The next instalment is over supper, and you're seeing each other.",
            "mild_success": "It's a long story, but a sweet one, and you start going out to hear the end.",
            "mild_failure": "They only want to talk about their caravan's plumbing.",
            "failure": "You ask about their ex by accident. There are tears.",
            "critical_failure": "You ask when the baby is due. There is no baby, and there is no coming back.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "conduct": "kind",
            "effects": {
                "happiness": "+M",
            },
            "checks": {
                "stress": -1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Swap the place cards",
            "description": "Make your own luck.",
            "critical_success": "You're now at the top table, eating the good puddings.",
            "success": "You end up next to the buffet, which was the plan all along.",
            "mild_success": "You end up by the buffet and the loo door.",
            "mild_failure": "You seat yourself at the children's table.",
            "failure": "You're caught with a fistful of cards.",
            "critical_failure": "The seating collapses, two families stop speaking and everyone saw you do it.",
            "standing": {
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "conduct": "shifty",
        },
        {
            "label": "Eat everyone's bread roll",
            "description": "Make friends with the bread.",
            "critical_success": "Six rolls, no regrets, and a compliment from the chef.",
            "success": "A very full, very contented evening.",
            "mild_success": "Four rolls and a slight ache.",
            "mild_failure": "The waiter saw.",
            "failure": "You get hiccups during the vows.",
            "critical_failure": "You choke on a crust and interrupt both sets of parents.",
            "effects": {
                "health": "+XS",
                "happiness": "+S",
            },
            "checks": {
                "health": 1,
            },
            "difficulty": "easy",
        },
    ],
}
