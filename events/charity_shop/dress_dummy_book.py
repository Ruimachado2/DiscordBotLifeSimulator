# The Scribbled Cookbook

EVENT = {
    "id": "thrift_annotated_cookbook",
    "title": "The Scribbled Cookbook",
    "description": "A cookbook on the shelf is crammed with pencil notes: 'NO', 'better with ginger', and on page sixty, 'never again, not after Norman'.",
    "options": [
        {
            "label": "Cook the page with all the ticks",
            "description": "Trust the pencil.",
            "critical_success": "It's the best meal you've ever made, and tucked in the next page is a ten pound note.",
            "success": "Delicious. Whoever held the pencil knew things.",
            "mild_success": "Very nice with more ginger.",
            "mild_failure": "The pencil didn't allow for your oven.",
            "failure": "The pan is beyond saving.",
            "critical_failure": "The pan catches fire, and the smoke brings the neighbours out, and not for a taste.",
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
                "money": "-XS",
            },
            "failure_effects": {
                "health": "-S",
                "stress": 15,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-S",
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Try page sixty",
            "description": "What could Norman have done?",
            "critical_success": "It's a triumph. Whatever went wrong before, it wasn't the recipe.",
            "success": "Rich, strange and worth it.",
            "mild_success": "Edible, with a feeling of being watched.",
            "mild_failure": "It won't set and stays runny.",
            "failure": "It makes you ill in a very unusual way.",
            "critical_failure": "The dish rises out of the tin and keeps rising.",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "health": -25,
                "stress": 15,
            },
            "difficulty": "hard",
            "checks": {
                "health": 1,
            },
        },
        {
            "label": "Add your own notes and give it back",
            "description": "Join the conversation.",
            "critical_success": "The original writer finds it, writes back and leaves you an envelope 'for the ginger tip'.",
            "success": "A week later there's a tick beside your note.",
            "mild_success": "You add one small exclamation mark.",
            "mild_failure": "Your pencil breaks.",
            "failure": "The volunteer catches you writing and you have to buy the book.",
            "critical_failure": "Your note is answered with 'NO', twice, in ink.",
            "effects": {
                "social": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "failure": "-XS",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Put it back",
            "description": "Some things are private.",
            "critical_success": "The volunteer is so pleased you left it that she gives you an old teapot worth a bit, which you sell.",
            "success": "You leave the secrets where they are.",
            "mild_success": "You wonder about Norman on the way out.",
            "mild_failure": "You can't stop wondering about Norman.",
            "failure": "You go back for it and it's gone.",
            "critical_failure": "You dream of nothing but ginger for a week.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": 15,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
