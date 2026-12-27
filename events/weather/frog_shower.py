# A Light Shower of Frogs

EVENT = {
    "id": "wx_frog_shower",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "A Light Shower of Frogs",
    "description": "The forecast said a light shower. It did not say of what. Small, damp, politically engaged frogs are landing softly all over the pavement.",
    "options": [
        {
            "label": "Catch them in a tea towel",
            "description": "A soft landing for all.",
            "critical_success": "You save hundreds. A delegation returns that evening to make you a Friend of the Pond, with a ribbon.",
            "success": "You catch plenty and set them down by the canal. They're grateful.",
            "mild_success": "You catch a few and drop a few, apologising.",
            "mild_failure": "One of them objects to the tea towel on principle.",
            "failure": "You miss every one, and they have long memories.",
            "critical_failure": "You flick one into a passing gentleman's hat. It was their leader.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "rep": {
                    "frogs": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "frogs": "-1",
                },
            },
            "critical_success_sets": {
                "rep": {
                    "frogs": "+1",
                },
            },
        },
        {
            "label": "Put up an umbrella",
            "description": "Sensible.",
            "critical_success": "They bounce merrily off and form a queue to have another go. A crowd pays to watch.",
            "success": "You stay dry and unfrogged.",
            "mild_success": "Only one gets down your neck.",
            "mild_failure": "They ride on top, chanting.",
            "failure": "The umbrella collapses under the weight of the debate.",
            "critical_failure": "Your umbrella catapults a frog through a shop window. You're the one holding it.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
        {
            "label": "Ask what they want",
            "description": "They seem to have a point.",
            "critical_success": "You draft their manifesto with them. It's the finest thing you've ever written.",
            "success": "You learn a great deal about drainage.",
            "mild_success": "They want something about lily pads. You nod.",
            "mild_failure": "They want you to sign a petition with a very wet pen.",
            "failure": "You're caught between two factions.",
            "critical_failure": "You say 'toad' by mistake.",
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "intelligence": "+M",
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
            "sets": {
                "rep": {
                    "frogs": "+1",
                },
            },
            "critical_failure_sets": {
                "rep": {
                    "frogs": "-2",
                },
            },
        },
    ],
}
