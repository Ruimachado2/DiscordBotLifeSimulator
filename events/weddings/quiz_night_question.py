# Question Ten

EVENT = {
    "id": "wed_quiz_night_question",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "partner": "dating",
    },
    "weight": 3,
    "title": "Question Ten",
    "description": "The quizmaster at the pub owes you a favour. He says question ten can be anything you like. {partner} is in charge of the answer sheet.",
    "options": [
        {
            "label": "Make it the big one",
            "description": "'Will you marry me?'",
            "critical_success": "They write YES in letters that fill the sheet, the pub erupts and the wedding party is later held on the very same spot.",
            "success": "They write yes and underline it twice. You're married by the next quiz season.",
            "mild_success": "They write 'oh go on then', which the quizmaster accepts. You're married.",
            "mild_failure": "They're at the bar for question ten.",
            "failure": "They write 'pass'.",
            "critical_failure": "Another table shouts yes first, and {partner} leaves with the answer sheet.",
            "sets": {
                "partner": "married",
            },
            "effects": {
                "happiness": "+XL",
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Make it about their favourite cheese",
            "description": "Build up to it.",
            "critical_success": "They glow all evening that you remembered, and you win the quiz.",
            "success": "A lovely moment, and one point.",
            "mild_success": "One point, and a look.",
            "mild_failure": "You had the wrong cheese.",
            "failure": "You had their ex's favourite cheese.",
            "critical_failure": "It starts a row about cheese that spreads to every table.",
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Concentrate on winning",
            "description": "There's a meat hamper.",
            "critical_success": "You win the hamper and {partner} calls you a marvel.",
            "success": "A strong second place.",
            "mild_success": "A middling night.",
            "mild_failure": "You argue about the capital of somewhere.",
            "failure": "Dead last.",
            "critical_failure": "You're disqualified for a phone you don't even own.",
            "effects": {
                "intelligence": "+M",
                "social": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Slip out for chips",
            "description": "Quiz nights are long.",
            "critical_success": "You share chips on the wall under the stars, and it's better than any quiz.",
            "success": "Good chips.",
            "mild_success": "Lukewarm chips.",
            "mild_failure": "The chip shop is shut.",
            "failure": "It rains on the chips.",
            "critical_failure": "You're locked out and {partner} has the coats.",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
            },
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
        },
    ],
}
