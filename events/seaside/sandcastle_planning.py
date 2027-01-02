# Planning Permission

EVENT = {
    "id": "sea_sandcastle_permit",
    "title": "Planning Permission",
    "description": "An official in a bright yellow vest has stopped you beside your sandcastle. It's over the permitted height, he says, and has 'a turret without consent'.",
    "options": [
        {
            "label": "Ask for permission now",
            "key": "apply_retrospectively",
            "description": "Fill in the form on the beach.",
            "critical_success": "The form is so fine that the council lists your castle as a building of interest and awards a small grant.",
            "success": "Approved, turret and all.",
            "mild_success": "Approved, on condition the turret is shorter.",
            "mild_failure": "The tide arrives before the stamp does.",
            "failure": "Refused, and there's a processing charge.",
            "critical_failure": "You're now the legal owner and liable for every wall on the beach.",
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 20,
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {"failure": "-S", "critical_failure": -200},
            "standing": {
                "critical_success": {
                    "council": "+1",
                },
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Defend the castle",
            "description": "With a moat and a spade.",
            "critical_success": "The whole beach comes to help you and the official runs away in a muddle, leaving his sandwiches.",
            "success": "You hold him off until his shift ends.",
            "mild_success": "You save the main tower and lose the gatehouse.",
            "mild_failure": "He simply steps over the moat.",
            "failure": "You flick sand into his flask and get fined.",
            "critical_failure": "You're marched off the beach in your swimming trunks, past everyone you know.",
            "effects": {
                "happiness": "+L",
                "fitness": "+S",
            },
            "failure_effects": {
                "stress": 20,
                "happiness": "-S",
            },
            "money_lost": {
                "failure": "-S",
            },
            "standing": {
                "failure": {
                    "council": "-1",
                },
                "critical_failure": {
                    "council": "-2",
                },
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Offer him a go",
            "description": "He looks like he wants one.",
            "critical_success": "He builds a second turret, weeps a little and tears up his notebook.",
            "success": "He kneels down and helps with the drawbridge.",
            "mild_success": "He pats one wall and calls it a verbal warning.",
            "mild_failure": "He says he isn't allowed to have fun on duty.",
            "failure": "He takes your bucket as evidence.",
            "critical_failure": "He takes it as bribery and writes three pages.",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "standing": {
                "critical_failure": {
                    "council": "-2",
                },
            },
            "conduct": "kind",
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Flatten it yourself",
            "description": "Better you than him.",
            "critical_success": "Jumping on it is the most satisfying thing you've done all year.",
            "success": "A few stamps and the matter is closed.",
            "mild_success": "You do it with regret.",
            "mild_failure": "You stamp on a buried stone.",
            "failure": "A small child cries and so do you.",
            "critical_failure": "It turns out to be someone else's castle.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-M",
                "health": "-XS",
            },
            "difficulty": "easy",
        },
    ],
}
