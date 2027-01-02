# One Leg Short

EVENT = {
    "id": "swim_synchronised",
    "title": "One Leg Short",
    "description": "The synchronised swimming team is a leg short, two in fact, and Brenda has spotted yours by the poolside. Rehearsal is now.",
    "options": [
        {
            "label": "Join the routine",
            "description": "Point your toes.",
            "critical_success": "You're so good that they build the whole routine round you and win the county rosette.",
            "success": "You go up, down and round, mostly when the others do.",
            "mild_success": "You're half a beat behind all night.",
            "mild_failure": "You surface facing the wrong way.",
            "failure": "You kick Brenda.",
            "critical_failure": "You drag the whole team under like a cake sinking.",
            "effects": {
                "fitness": "+M",
                "social": "+M",
            },
            "failure_effects": {
                "health": -15,
                "social": "-S",
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
                "social": 1,
            },
        },
        {
            "label": "Run the music",
            "key": "work_the_music",
            "description": "By the plug socket, carefully.",
            "critical_success": "Your timing is immaculate and Brenda gives you a share of the prize money.",
            "success": "Every splash lands on the beat.",
            "mild_success": "The music skips once.",
            "mild_failure": "You play the weather report for ships.",
            "failure": "You knock the speaker in the pool. It was unplugged, thank goodness, but you pay for it.",
            "critical_failure": "You play your own recorded singing to the full baths.",
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "failure": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Design the swimming caps",
            "description": "With sequins.",
            "critical_success": "The caps are a sensation and a shop orders two dozen.",
            "success": "The team looks magnificent.",
            "mild_success": "Most of the sequins stay on.",
            "mild_failure": "The sequins come off in the water.",
            "failure": "The sequins block the filter, and you pay to have it cleared.",
            "critical_failure": "The caps shrink onto six heads, and you're billed for six haircuts.",
            "effects": {
                "happiness": "+M",
                "money": "-XS",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-M",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Say your legs are busy",
            "description": "Sit on the side.",
            "critical_success": "You judge instead, so wisely that they give you an envelope of money for your costs.",
            "success": "You watch a lovely rehearsal from a warm bench.",
            "mild_success": "You're given the towels to hold.",
            "mild_failure": "You're splashed from six directions.",
            "failure": "Brenda takes it very personally.",
            "critical_failure": "You slip on the side and join the routine after all, clothed.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-S",
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "difficulty": "easy",
        },
    ],
}
