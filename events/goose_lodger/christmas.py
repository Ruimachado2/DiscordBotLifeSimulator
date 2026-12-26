# Christmas dinner with a goose at the table.

EVENT = {
    "id": "goose_lodger_christmas",
    "title": "What's for Dinner",
    "description": "It's Christmas. The goose has laid the table and is sitting at the head of it. Nobody is mentioning what's usually served.",
    "season": "festive",
    "weight": 3,
    "conditions": {
        "flags": ["goose_lodger"],
    },
    "options": [
        {
            "label": "Serve a nut roast",
            "description": "Quickly. Cheerfully.",
            "critical_failure": "You call it 'the bird' by habit. Silence until New Year.",
            "failure": "The goose sends it back.",
            "mild_failure": "A tense meal.",
            "mild_success": "It goes down well enough.",
            "success": "A lovely, careful, goose-friendly dinner.",
            "critical_success": "The goose is so touched that it gives you a present.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Raise the subject",
            "description": "Somebody has to.",
            "critical_failure": "It leaves the room and returns with forty friends.",
            "failure": "It stares at you over the sprouts.",
            "mild_failure": "A long talk about tradition. Too long.",
            "mild_success": "You agree never to speak of it.",
            "success": "You both laugh, a bit nervously, then properly.",
            "critical_success": "It's the most honest Christmas either of you has had.",
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+L",
            },
        },
    ],
}
