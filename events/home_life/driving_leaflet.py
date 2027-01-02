# It's Never Too Late

EVENT = {
    "id": "home_driving_leaflet",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "experiences": ["-driving"],
        "age": {
            "min": 21,
        },
    },
    "weight": 5,
    "title": "It's Never Too Late",
    "description": "A leaflet lands on the mat: PATIENT INSTRUCTOR. ANY AGE. WE HAVE SEEN WORSE.",
    "options": [
        {
            "label": "Book the course",
            "description": "Ten lessons.",
            "critical_success": "You pass in six lessons and the instructor asks for your autograph.",
            "success": "You pass. The world has suddenly got much bigger.",
            "mild_success": "You pass on the last lesson, with a long list of small mistakes.",
            "mild_failure": "Ten lessons, no licence.",
            "failure": "You fail on the hill start, twice in one test.",
            "critical_failure": "The instructor adds your name to the bottom of the leaflet as a warning.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+L",
                "stress": "+XS",
                "money": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Ask if they've really seen worse",
            "description": "Test the claim.",
            "critical_success": "The instructor tells you every tale and teaches you for biscuits until you pass.",
            "success": "You get on very well, and pass in no time.",
            "mild_success": "You pass, and end up in one of the tales.",
            "mild_failure": "After hearing them, you're too scared.",
            "failure": "You're now the worst they've seen.",
            "critical_failure": "You're so bad that the leaflet is withdrawn.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Practise on a borrowed mower",
            "description": "Start slow.",
            "critical_success": "Your lawn stripes win admiration up and down the road.",
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
            "success": "A very enjoyable afternoon.",
            "mild_success": "You mow a wobbly circle.",
            "mild_failure": "It won't start.",
            "failure": "You mow the flower bed.",
            "critical_failure": "You mow straight through the fence into next door's gnomes.",
            "money_lost": {
                "critical_failure": "-S",
            },
            "effects": {
                "fitness": "+S",
                "happiness": "+M",
            },
            "checks": {
                "happiness": 1,
            },
        },
        {
            "label": "Put it in the recycling",
            "description": "Legs have served you so far.",
            "critical_success": "You walk everywhere and have never felt better.",
            "success": "A brisk, healthy month.",
            "mild_success": "Your shoes wear through.",
            "mild_failure": "It rains every time you go out.",
            "failure": "You miss the last bus in a downpour.",
            "critical_failure": "The bin lorry rejects your recycling with a note.",
            "effects": {
                "health": "+S",
                "stress": "-XS",
            },
            "difficulty": "easy",
        },
    ],
}
