# The Scales Have Opinions

EVENT = {
    "id": "post_opinionated_scales",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Scales Have Opinions",
    "description": "The post office has new talking scales. They weigh your parcel, hum, and ask in front of everyone, 'And what's in here, then?'",
    "options": [
        {
            "label": "Answer honestly",
            "conduct": "honest",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_stamp_talk",
                                "option": "mime_the_whole_thing",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You answer in mime, as you did above the chemist. 'Lovely,' say the scales, and charge you the lowest rate going.",
                    "mild_failure": "You mime 'socks'. The scales want to know whose, and why, and when last washed.",
                },
            ],
            "description": "It's only some socks.",
            "critical_success": "The scales are charmed. They declare your socks weightless and every appliance in town hears how nice you are.",
            "success": "'Lovely,' say the scales, and charge you the lowest rate going.",
            "mild_success": "'If you say so,' say the scales, and weigh it again.",
            "mild_failure": "The scales want to know whose socks, and why, and when last washed.",
            "failure": "The scales announce that they've never heard such a story and call a supervisor.",
            "critical_failure": "The scales broadcast the state of your socks to the whole shop.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
                "happiness": "+S",
            },
            "difficulty": "easy",
            "sets": {
                "rep": {
                    "appliances": "+1",
                },
            },
            "failure_sets": {
                "flags": ["mood_humiliated"],
            },
        },
        {
            "label": "Tell them to mind their business",
            "description": "They're scales.",
            "critical_success": "The scales go quiet, then respectful. You're the only customer they call by surname.",
            "success": "They sniff and do their job in silence.",
            "mild_success": "They do their job, slowly.",
            "mild_failure": "They add a pound out of spite, and you pay it.",
            "failure": "They refuse you service until you apologise to the pan.",
            "critical_failure": "They tell every toaster you own what you said. Breakfast is never the same.",
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": 15,
            },
            "money_lost": {
                "mild_failure": "-XS",
            },
            "sets": {
                "rep": {
                    "appliances": "-1",
                },
            },
            "failure_sets": {
                "rep": {
                    "appliances": "-2",
                },
            },
        },
        {
            "label": "Lean on the scales",
            "description": "If they're so clever.",
            "critical_success": "They're so confused that they pay you to post it.",
            "success": "You lift instead of lean, and get half price. Smooth.",
            "mild_success": "They suspect something, but can't prove it.",
            "mild_failure": "'Is that an elbow?' they ask, loudly.",
            "failure": "You're charged for posting your own arm.",
            "critical_failure": "You go through the counter. The repairs are on you, and so is the elbow.",
            "conditions": {
                "personality": {
                    "daring": {
                        "min": 1,
                    },
                },
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "failure": "-XS",
                "critical_failure": "-M",
            },
        },
    ],
}
