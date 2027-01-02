# Two Lines

EVENT = {
    "id": "rel_little_blue_line",
    "stages": ["young_adult", "adult"],
    "conditions": {
        "partner": ["dating", "married"],
        "children": {
            "max": 3,
        },
    },
    "max_age": 45,
    "weight": 2,
    "sets": {
        "children": "+1",
    },
    "title": "Two Lines",
    "description": "{partner} comes out of the bathroom holding a little stick and grinning in a slightly terrified way. There are two lines on it. A baby is coming.",
    "options": [
        {
            "label": "Start a list of names",
            "description": "Four hundred should do.",
            "critical_success": "You agree on the perfect name first time, which has never happened to anybody.",
            "success": "A lovely evening of names.",
            "mild_success": "You agree on a middle name.",
            "mild_failure": "Every name reminds one of you of a bully.",
            "failure": "The list becomes two rival lists.",
            "critical_failure": "For a joke you write 'Sprout' on the form as the name, and nearly post it.",
            "effects": {
                "happiness": "+L",
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Tell the whole barbecue",
            "description": "Why keep it in?",
            "critical_success": "The street throws you a party and knits an entire wardrobe.",
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
            },
            "success": "Cheers, hugs and free advice.",
            "mild_success": "Mostly advice.",
            "mild_failure": "Someone's uncle tells a very long birth story.",
            "failure": "{partner} wanted to tell their mum first.",
            "critical_failure": "You announce it over the karaoke to someone else's engagement party.",
            "effects": {
                "happiness": "+M",
                "social": "+L",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Take it one day at a time",
            "description": "Tea first.",
            "critical_success": "The calmest nine months anyone has known.",
            "success": "Slow, sensible and happy.",
            "mild_success": "Calm on most days.",
            "mild_failure": "The calm lasts until the first pram catalogue.",
            "failure": "You lie awake counting nappies.",
            "critical_failure": "You're so calm that you forget to buy anything, and the baby sleeps in a drawer.",
            "effects": {
                "stress": "-S",
                "health": "+XS",
            },
            "difficulty": "easy",
        },
        {
            "label": "Take on extra work",
            "description": "Babies are expensive.",
            "critical_success": "A big odd job comes your way and the nursery is paid for twice over.",
            "success": "You put a tidy sum by.",
            "mild_success": "You put a little by.",
            "mild_failure": "The odd jobs dry up.",
            "failure": "You're too tired to stand.",
            "critical_failure": "You fall asleep halfway through painting a stranger's fence and are sent home unpaid.",
            "effects": {
                "money": "+M",
                "stress": "+M",
            },
            "checks": {
                "fitness": 1,
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
