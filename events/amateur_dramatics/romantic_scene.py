# The Kissing Scene

EVENT = {
    "id": "play_romantic_scene",
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The Kissing Scene",
    "description": "The script says THEY EMBRACE. Your co-star has a cold sore, a pickled onion habit and very earnest eyes.",
    "conditions": {
        "partner": "single",
    },
    "options": [
        {
            "label": "Commit to it",
            "description": "For the theatre.",
            "critical_success": "The chemistry is so electric the front row fans themselves with programmes.",
            "success": "A tasteful, convincing embrace and only a faint tang of onion.",
            "mild_success": "You manage it at an angle.",
            "mild_failure": "You bump noses three times.",
            "failure": "Your false moustache transfers to them.",
            "critical_failure": "You sneeze at the crucial moment, fully, directly.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Fake it with an angle",
            "conduct": "shifty",
            "description": "Old stage trick.",
            "critical_success": "So well done that half the town is sure you're courting.",
            "success": "From the seats it looks like the real thing.",
            "mild_success": "From most seats it looks all right.",
            "mild_failure": "From the side seats you're plainly inspecting an ear.",
            "failure": "You miss by a foot.",
            "critical_failure": "You overbalance and take them into the orchestra, which is one man with a keyboard.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Suggest a handshake",
            "description": "A period-accurate handshake.",
            "critical_success": "The handshake is so charged with longing that the audience weeps.",
            "success": "The director shrugs and allows it.",
            "mild_success": "Allowed, with grumbling.",
            "mild_failure": "Your co-star takes it personally.",
            "failure": "The handshake goes on far too long.",
            "critical_failure": "Your co-star bursts into tears and the whole cast takes their side.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
            },
        },
    ],
}
