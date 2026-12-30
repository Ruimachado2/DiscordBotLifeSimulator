# The Biscuit Says Today

EVENT = {
    "id": "date_fortune_biscuit",
    "stages": ["teen", "young_adult"],
    "conditions": {
        "partner": "single",
    },
    "weight": 2.5,
    "title": "The Biscuit Says Today",
    "description": "At the night market your fortune biscuit reads: THE NEXT PERSON. You look up. The next person is reading theirs and looking straight at you.",
    "options": [
        {
            "label": "Show them yours",
            "description": "It's only polite.",
            "critical_success": "Theirs says THIS ONE. The stallholder throws in free noodles to celebrate, and you never look back.",
            "success": "Theirs says ABOUT TIME. You're an item before the lanterns are out.",
            "mild_success": "Theirs says GO ON THEN, so they do. You're seeing each other.",
            "mild_failure": "Theirs is about lucky numbers.",
            "failure": "They say they don't believe in biscuits.",
            "critical_failure": "Their biscuit says RUN. They do.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+L",
            },
            "checks": {
                "happiness": 1,
            },
        },
        {
            "label": "Eat the evidence",
            "description": "Make your own luck.",
            "critical_success": "You chat them up with a mouth full of crumbs and it's the best line they ever heard. You're a couple.",
            "success": "Your own patter does the job, and soon you're going out.",
            "mild_success": "It takes a lot of noodles, but you start seeing each other.",
            "mild_failure": "You cough crumbs at them.",
            "failure": "You swallow the paper and have to sit down.",
            "critical_failure": "You spray crumbs, they spray drink and you both leave in opposite directions.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Ask the stallholder to explain",
            "description": "Who writes these?",
            "critical_success": "The stallholder confesses all, and gives you a job lot of very nice ones.",
            "success": "An interesting ten minutes about printing.",
            "mild_success": "A short answer.",
            "mild_failure": "'They're just biscuits.'",
            "failure": "You're charged for a second one.",
            "money_lost": {
                "failure": "-XS",
            },
            "critical_failure": "The stallholder is offended and bans you from noodles.",
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Put it in your pocket and go home",
            "description": "Fortune can wait.",
            "critical_success": "You find a fiver on the way. So that's what it meant.",
            "money_gained": {
                "critical_success": 5,
            },
            "success": "A quiet night in.",
            "mild_success": "A quiet, curious night.",
            "mild_failure": "You wonder about it all evening.",
            "failure": "You wonder about it all week.",
            "critical_failure": "The biscuit goes through the wash in your best trousers, and you find crumbs for ever.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
