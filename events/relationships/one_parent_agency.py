# Room at Your Table

EVENT = {
    "id": "rel_adopt_on_your_own",
    "stages": ["adult", "senior"],
    "conditions": {
        "partner": "single",
        "children": {
            "max": 1,
        },
        "money": {
            "min": 0,
        },
    },
    "max_age": 55,
    "weight": 2.5,
    "title": "Room at Your Table",
    "description": "A poster on the bus shelter asks: 'Could you be somebody's grown-up?' You read it three times and miss your bus.",
    "options": [
        {
            "label": "Apply",
            "description": "Yes, you could.",
            "critical_success": "They call within the week. A child arrives with a suitcase and a firm opinion about toast, and it's love at once.",
            "success": "After months of visits, a child comes home to you.",
            "mild_success": "After a long wait and a lost file, a child comes home to you.",
            "mild_failure": "They ask you to try again when things are calmer.",
            "failure": "The person checking your home doesn't like your stairs. It's a no, for now.",
            "critical_failure": "The person checking your home arrives just as the chip pan catches fire.",
            "sets": {
                "children": "+1",
            },
            "conduct": "kind",
            "effects": {
                "happiness": "+L",
                "stress": "+M",
                "money": "-S",
            },
            "checks": {
                "social": 1,
                "stress": -1,
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Foster for a fortnight first",
            "description": "Try it out.",
            "critical_success": "The fortnight goes so well you get a card every birthday after.",
            "success": "A tiring, lovely two weeks.",
            "mild_success": "You manage, on fish fingers.",
            "mild_failure": "You're hopeless at bedtime.",
            "failure": "The child beats you at everything and tells everyone.",
            "critical_failure": "You lose a school shoe, a lunchbox and your dignity.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "happiness": 1,
            },
            "conduct": "kind",
        },
        {
            "label": "Volunteer at the after-school club",
            "description": "Start small.",
            "critical_success": "The children vote you the best grown-up in the building.",
            "success": "A rewarding few evenings.",
            "mild_success": "You're good at glue.",
            "mild_failure": "You're put in charge of glitter.",
            "failure": "A small person cuts your hair.",
            "critical_failure": "You're locked in the craft cupboard until home time.",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Get a plant",
            "description": "One thing at a time.",
            "critical_success": "It flowers in a week and you're absurdly proud.",
            "success": "It's still alive.",
            "mild_success": "It's mostly alive.",
            "mild_failure": "It droops.",
            "failure": "You overwater it into soup.",
            "critical_failure": "It dies overnight, and the poster seems to be looking at you.",
            "effects": {
                "stress": "-S",
                "happiness": "+XS",
            },
            "difficulty": "easy",
        },
    ],
}
