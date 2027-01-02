# The Thursday Tea Dance

EVENT = {
    "id": "date_tea_dance",
    "stages": ["senior"],
    "conditions": {
        "partner": "single",
    },
    "weight": 4,
    "title": "The Thursday Tea Dance",
    "description": "The church hall smells of egg sandwiches. A stranger with a very straight back and polished shoes is looking for someone to waltz with.",
    "options": [
        {
            "label": "Take the floor",
            "description": "One, two, three.",
            "critical_success": "You waltz so well that the hall stops to watch. You walk home arm in arm and stay that way.",
            "success": "You only tread on them twice. They ask to be your regular partner, on and off the floor.",
            "mild_success": "It's more of a shuffle, but a friendly one, and you're a couple by the time of the raffle.",
            "mild_failure": "Your knee clicks in time with the music and you have to sit down.",
            "failure": "You lead them into the tea urn.",
            "critical_failure": "You knock over three couples and all the little flags.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+L",
                "fitness": "+S",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Bring them a sandwich",
            "description": "The quieter approach.",
            "critical_success": "It's their favourite, and you knew without asking. They hold your hand under the table and that's it, you're a couple.",
            "success": "You talk through four dances and agree you're a couple.",
            "mild_success": "They don't care for egg, but they care for you. You're seeing each other.",
            "mild_failure": "They're already eating a better sandwich.",
            "failure": "You spill the tea down their front.",
            "critical_failure": "The sandwich goes on their polished shoe, filling side down.",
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
            "difficulty": "easy",
        },
        {
            "label": "Run the raffle",
            "description": "Somebody has to.",
            "critical_success": "You sell every ticket and win the hamper honestly.",
            "success": "The raffle raises a record sum for the roof.",
            "mild_success": "A decent evening, apart from the unwanted bath salts.",
            "mild_failure": "You give the same ticket to two people.",
            "failure": "The whole book of tickets goes missing and turns up in your own pocket, awkwardly.",
            "critical_failure": "The winner is allergic to everything in the hamper and says so for an hour.",
            "effects": {
                "social": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Watch from the side",
            "description": "Feet up, tea in hand.",
            "critical_success": "The pianist plays your favourite song, just for you.",
            "success": "A lovely restful afternoon.",
            "mild_success": "Pleasant, apart from the cold wind from the door.",
            "mild_failure": "You nod off and miss the sandwiches.",
            "failure": "You're woken by a conga.",
            "critical_failure": "The conga takes you with it.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
