# The Brisk Dip

EVENT = {
    "id": "sea_brisk_dip",
    "title": "The Brisk Dip",
    "description": (
        "The sea at Little Bracing is the colour of washing-up water. A woman of about ninety strides out of it, "
        "tells you it's lovely and waits to see what you do."
    ),
    "options": [
        {
            "label": "Charge straight in",
            "description": "No thinking.",
            "critical_success": "You swim like a seal and come out glowing. She awards you her spare bobble hat.",
            "success": "Freezing, then glorious. You feel very alive.",
            "mild_success": "In to the waist counts. You say it counts.",
            "mild_failure": "You scream at ankle depth and keep screaming.",
            "failure": "A wave knocks you over and fills your swimming costume with pebbles.",
            "critical_failure": "A wave takes your swimming things. The walk up the beach is long.",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"health": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "sets": {"flags": ["mood_pumped"]},
            "failure_sets": {"flags": ["mood_soggy"]},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "season_winter_gym_resolution",
                                "option": "cold_water_swimming",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You have done this in a winter lake. Little Bracing is a warm bath, and she is most impressed.",
                    "mild_success": "The winter lake taught you a lot. In to the waist, with dignity.",
                }
            ],
        },
        {
            "label": "Paddle with trousers rolled",
            "description": "The traditional compromise.",
            "critical_success": "Paddling perfection. You find a bank note floating by your shin.",
            "success": "Cold toes, happy heart.",
            "mild_success": "A nice paddle, slightly damp knees.",
            "mild_failure": "The trousers unroll.",
            "failure": "A wave you did not see coming reaches your chest.",
            "critical_failure": "You step on something that was busy and did not wish to be stepped on.",
            "critical_failure_effects": {"health": -20},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Hold her towel",
            "description": "Somebody has to.",
            "critical_success": "She tells you all the shocking history of the town. You will be telling people about it for months.",
            "success": "A dry, pleasant chat and a mint humbug.",
            "mild_success": "She talks about her hips.",
            "mild_failure": "The towel blows away and you chase it.",
            "failure": "She goes back in and you wait an hour, worrying.",
            "critical_failure": "You drop her towel in the sea and she tells you off.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
        },
    ],
}
