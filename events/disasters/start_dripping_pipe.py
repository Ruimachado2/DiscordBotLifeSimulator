# Can start a spreading flood (data/disasters.py).

EVENT = {
    "id": "disaster_start_dripping_pipe",
    "title": "Drip. Drip. Drip.",
    "description": (
        "There's a drip coming from under the bathroom sink. Just a little one. One "
        "drop every few seconds into a puddle the size of a saucer.\n\n"
        "You've watched exactly one plumbing video. You were eating crisps at the time."
    ),
    "options": [
        {
            "label": "Fix it yourself",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_dripping_tap",
                                "option": "fix_it_yourself",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You've beaten the tap. The pipe never stood a chance.",
                    "failure": "Beating the tap made you too confident. The pipe comes off in your hand and the bathroom floods.",
                },
            ],
            "description": "How hard can a pipe be?",
            "critical_success": "You fix it in five minutes with a spanner and a bit of tape. You feel like a god of pipes.",
            "success": "After an hour of swearing, the drip stops. You're a plumber now. You might put it on your CV.",
            "mild_success": "It stops, mostly. You put a bowl under it just in case.",
            "mild_failure": "You loosen the wrong nut. The drip becomes a stream. The bathroom is flooding.",
            "failure": "The pipe comes off in your hand. Water everywhere. The bathroom is flooding.",
            "critical_failure": "The pipe bursts like a fountain in a park. You stand in it, holding a spanner, as the flood begins.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["disaster_flood"]},
        },
        {
            "label": "Call a plumber",
            "description": "It'll cost you, but it'll be done right.",
            "critical_success": "The plumber comes straight away, fixes it, and refuses payment because you remind her of her nephew.",
            "success": "The plumber fixes it in ten minutes and charges you for an hour. Fair enough.",
            "mild_success": "The plumber fixes it, then finds three other things wrong. Expensive, but dry.",
            "mild_failure": "The plumber can't come till next week. By then, it's not a drip.",
            "failure": "The plumber makes it worse, then leaves for 'parts'. The bathroom floods.",
            "critical_failure": "The plumber is a fake. He takes the money and the toilet seat. The bathroom floods.",
            "checks": {"social": 1},
            "effects": {"money": "-M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["disaster_flood"]},
        },
        {
            "label": "Put a bucket under it and forget about it",
            "description": "You can deal with it later.",
            "critical_success": "The drip stops on its own a week later. You're very glad you waited.",
            "success": "The bucket works. You empty it every few days. It's fine.",
            "mild_success": "The bucket works, though you keep kicking it over in the night.",
            "mild_failure": "You forget the bucket for a week. It overflows. The bathroom floods.",
            "failure": "The drip becomes a trickle becomes a gush. The bucket was a nice thought. Flood.",
            "critical_failure": "You go on holiday for the weekend. You come back to a swimming pool, where your furniture used to be.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["disaster_flood"]},
            "critical_failure_effects": {"stress": 25},
            "money_lost": {"critical_failure": -220},
        },
    ],
}
