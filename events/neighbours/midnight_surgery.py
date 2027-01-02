# A vampire councillor's surgery.

EVENT = {
    "id": "neighbours_midnight_surgery",
    "title": "Surgery at Midnight",
    "description": "As a councillor, you now hold your meetings for residents at midnight. In the queue are mostly night bakers, people who can't sleep and one very old gentleman who says he knows your family.",
    "forms": ["vampire"],
    "weight": 3,
    "conditions": {
        "flags": ["elected_councillor"],
    },
    "options": [
        {
            "label": "Hear every case",
            "description": "You've got all night.",
            "critical_failure": "You nod off at dawn with the blinds open.",
            "failure": "You promise the same parking space to four people.",
            "mild_failure": "You talk about holes in the road until five.",
            "mild_success": "A useful night's work.",
            "success": "Every problem solved before sunrise.",
            "critical_success": "The night shift of the whole town would die for you. One offers.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "rep": {
                    "council": "+1",
                },
            },
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "See the old gentleman first",
            "description": "He's been waiting a while.",
            "critical_failure": "He wants his castle back and you're living in it, apparently.",
            "failure": "He talks about 1740 until daybreak.",
            "mild_failure": "He objects to streetlamps.",
            "mild_success": "He goes away content.",
            "success": "He's charmed and tells the other vampires.",
            "critical_success": "He promises to support you for life, and his life is very long.",
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "rep": {
                    "vampires": "+2",
                },
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
    ],
}
