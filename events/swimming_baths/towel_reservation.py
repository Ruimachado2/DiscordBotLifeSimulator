# The Sauna

EVENT = {
    "id": "swim_sauna_bench",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Sauna",
    "description": "The baths have opened a sauna the size of a garden shed. Inside are three strangers, a bucket and a sign that says 'Ladle With Care'.",
    "options": [
        {
            "label": "Ladle with great care",
            "description": "One polite splash.",
            "critical_success": "Perfect steam. The strangers applaud and one of them turns out to want to hire you for something well paid.",
            "success": "A lovely hiss, and everyone sighs happily.",
            "mild_success": "A small, timid puff.",
            "mild_failure": "You drip on the man next to you.",
            "failure": "You ladle your own foot.",
            "critical_failure": "You tip in the whole bucket and everyone flees, pink and shouting.",
            "effects": {
                "health": "+S",
                "stress": "-M",
            },
            "failure_effects": {
                "health": "-S",
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Outlast them all",
            "description": "A silent contest.",
            "critical_success": "The last stranger bows as he leaves and you emerge glowing, a legend of the bench.",
            "success": "You win, pink and proud.",
            "mild_success": "You beat two of them.",
            "mild_failure": "You come last but one.",
            "failure": "You go very swimmy and have to be fanned.",
            "critical_failure": "You're carried out on a float and revived with squash.",
            "effects": {
                "fitness": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-L",
            },
            "difficulty": "hard",
            "checks": {
                "health": 1,
            },
        },
        {
            "label": "Make conversation",
            "description": "It's a small room.",
            "critical_success": "By the end you've all swapped numbers and one has repaid you a fiver you'd forgotten lending.",
            "success": "A warm and frank chat about marrows.",
            "mild_success": "One of them answers.",
            "mild_failure": "Your voice sounds far too loud.",
            "failure": "You ask a stranger something very personal.",
            "critical_failure": "You discover you've been discussing the manager, to the manager.",
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "social": "-M",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Peer in and have a shower",
            "description": "Too hot for you.",
            "critical_success": "The shower is perfect and somebody has left a winning scratch card on the ledge that nobody claims.",
            "success": "Cool, clean and clever.",
            "mild_success": "The water is tepid.",
            "mild_failure": "The water is freezing.",
            "failure": "You slip on someone's soap.",
            "critical_failure": "The shower won't stop and you have to fetch help in your towel.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "difficulty": "easy",
        },
    ],
}
