# Dad Has Cleared His Sunday

EVENT = {
    "id": "family_dad_driving_lessons",
    "stages": ["teen", "young_adult"],
    "conditions": {
        "experiences": ["-driving"],
        "living": "parents",
    },
    "weight": 5,
    "title": "Dad Has Cleared His Sunday",
    "description": "Dad has bought special driving gloves. 'Sunday,' he says. 'You, me and the open road. Well, the trading estate.'",
    "options": [
        {
            "label": "Do as he says",
            "description": "Mirror, mirror, mirror.",
            "critical_success": "You're a natural. Dad pretends he has something in his eye when you pass your test.",
            "success": "A few Sundays later you pass your test, and Dad tells everyone.",
            "mild_success": "You pass in the end. Dad says 'mirror' in his sleep now.",
            "mild_failure": "You stall until teatime. He takes off the gloves.",
            "failure": "You clip a bollard and lessons are postponed.",
            "critical_failure": "You drive over Dad's sandwiches and then into a skip.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+M",
            },
            "checks": {
                "stress": -1,
            },
        },
        {
            "label": "Argue about clutch control",
            "description": "You've read about it.",
            "critical_success": "You were right. He concedes, in writing, and you pass first time.",
            "success": "The argument lasts a month, and then you pass.",
            "mild_success": "You pass, and neither of you admits who was right.",
            "mild_failure": "He gets out and walks home.",
            "failure": "You're both banned from the trading estate.",
            "critical_failure": "The clutch gives up in protest, and so does Dad.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": 20,
            },
        },
        {
            "label": "Bring Mum as referee",
            "description": "Safety in numbers.",
            "critical_success": "Mum runs it like a military operation and you pass with no faults.",
            "success": "With Mum keeping the peace, you pass.",
            "mild_success": "You pass, though Mum and Dad are now arguing about their own parking.",
            "mild_failure": "They argue so much you never leave the drive.",
            "failure": "Mum takes over and drives home herself.",
            "critical_failure": "Your parents have the biggest argument in ten years with you in the middle.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Fake a headache",
            "description": "Not this Sunday.",
            "critical_success": "Dad brings you soup and watches films with you all day.",
            "success": "A peaceful Sunday.",
            "mild_success": "Peaceful, if you stay lying down.",
            "mild_failure": "He's not convinced.",
            "failure": "He makes you wash the gloves.",
            "critical_failure": "Mum calls the doctor, who sees right through you.",
            "effects": {
                "stress": "-S",
                "health": "+XS",
            },
            "difficulty": "easy",
            "conduct": "shifty",
        },
    ],
}
