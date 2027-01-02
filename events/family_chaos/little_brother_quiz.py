# Little Brother's Road Signs

EVENT = {
    "id": "family_brother_quizzes_you",
    "stages": ["teen", "young_adult"],
    "conditions": {
        "experiences": ["-driving"],
    },
    "weight": 4,
    "title": "Little Brother's Road Signs",
    "description": "Your little brother has made flash cards of road signs, drawn from memory. He insists you learn to drive, with him as your theory examiner.",
    "options": [
        {
            "label": "Study his cards",
            "description": "Is that a deer or a bin?",
            "critical_success": "His cards were oddly perfect. You sail through both tests and give him the certificate.",
            "success": "You pass both tests. He claims full credit.",
            "mild_success": "You pass, despite believing in a sign for 'sad cow'.",
            "mild_failure": "You fail the theory on the sad cow question.",
            "failure": "You fail both tests.",
            "critical_failure": "You answer 'sad cow' aloud to a police officer.",
            "sets": {
                "experiences": ["driving"],
            },
            "conduct": "kind",
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
        },
        {
            "label": "Correct his drawings",
            "description": "With a proper book.",
            "critical_success": "You both learn every sign, you pass first time and he wants to be an examiner.",
            "success": "The book does the trick and you pass.",
            "mild_success": "You pass, though he is still sulking.",
            "mild_failure": "He tears up the book.",
            "failure": "You mix up the book and his cards.",
            "critical_failure": "He tells Mum you called his art rubbish, and lessons are off.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "intelligence": "+M",
                "social": "+XS",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Promise him the first lift",
            "description": "Motivation.",
            "critical_success": "You pass, and his first lift is to the chip shop with all the windows down.",
            "success": "You pass and keep your promise.",
            "mild_success": "You pass, and he now wants lifts every day.",
            "mild_failure": "You don't pass, and he keeps a tally.",
            "failure": "You don't pass, and he tells the neighbours.",
            "critical_failure": "He draws you a licence, which you try to use.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+L",
                "stress": "+XS",
            },
            "checks": {
                "happiness": 1,
            },
        },
        {
            "label": "Challenge him to a bike race",
            "description": "Who needs cars.",
            "critical_success": "A glorious tie and ice creams all round.",
            "success": "You win, just.",
            "mild_success": "He wins and is very annoying about it.",
            "mild_failure": "Your chain comes off.",
            "failure": "You fall in the nettles.",
            "critical_failure": "You fall in the nettles and he sells tickets.",
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "checks": {
                "fitness": 1,
            },
            "difficulty": "easy",
            "failure_effects": {
                "health": "-XS",
            },
        },
    ],
}
