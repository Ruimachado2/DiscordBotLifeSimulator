# The Lucky Box

EVENT = {
    "id": "thrift_mystery_box",
    "title": "The Lucky Box",
    "description": "By the till is a closed box marked 'Mystery, £5'. It's heavy, nothing moves inside it and the volunteer won't look at you.",
    "options": [
        {
            "label": "Buy it",
            "description": "Take a chance.",
            "critical_success": "Inside is a solid silver teapot, which the antique seller across the road buys at once.",
            "success": "A decent set of coins and a very nice scarf.",
            "mild_success": "Some useful tea towels.",
            "mild_failure": "Forty-one lids and no pots.",
            "failure": "Damp old catalogues and a smell that moves in.",
            "critical_failure": "Inside is a sleeping wasp nest. It wakes up. There are far more wasps than one box should hold, and you had already closed your door to keep your cheap find secret.",
            "effects": {
                "happiness": "+M",
                "money": "-XS",
            },
            "failure_effects": {
                "happiness": "-S",
                "stress": "+S",
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+L",
                "success": "+S",
            },
            "deadly": "Bought a box of wasps",
        },
        {
            "label": "Shake it and listen",
            "description": "Use science.",
            "critical_success": "You work out exactly what's inside, and the volunteer is so impressed that she pays you to sort the rest.",
            "success": "You deduce it's books and feel very sharp.",
            "mild_success": "You narrow it down to 'something'.",
            "mild_failure": "Something inside breaks.",
            "failure": "You're made to pay for the thing you broke.",
            "critical_failure": "It shakes back, you drop it, and you pay for whatever was in there.",
            "effects": {
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Persuade the volunteer to tell",
            "description": "Charm.",
            "critical_success": "She cracks, whispers that it's the good stuff and lets you have it free.",
            "success": "A wink tells you not to buy it, and she shows you a good deal instead.",
            "mild_success": "She says she has promised to keep it secret.",
            "mild_failure": "She calls the manager.",
            "failure": "You're banned from the till end of the shop.",
            "critical_failure": "She bursts into tears and the whole queue turns on you.",
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "social": "-M",
                "stress": 15,
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Leave it be",
            "description": "Some boxes stay shut.",
            "critical_success": "On the way out you find a five pound note stuck to your shoe.",
            "success": "You save your money and feel wise.",
            "mild_success": "You think about the box all day.",
            "mild_failure": "You dream about the box.",
            "failure": "You see someone else open it and find something wonderful.",
            "critical_failure": "The box is delivered to your door with a bill.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
