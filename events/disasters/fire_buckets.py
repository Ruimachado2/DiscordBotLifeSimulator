# A fire, and neighbours who like you.

EVENT = {
    "id": "disaster_fire_buckets",
    "faction": "neighbours",
    "title": "Buckets From Every Door",
    "description": "You've barely shouted 'fire' and the neighbours are on the path in their slippers, each holding a bucket and an opinion.",
    "no_tokens": True,
    "weight": 3,
    "conditions": {
        "flags": ["disaster_fire"],
        "rep": {
            "neighbours": {
                "min": 4,
            },
        },
    },
    "options": [
        {
            "label": "Form a bucket chain",
            "description": "You at the front.",
            "critical_failure": "The chain forms a circle and soaks itself.",
            "failure": "Nobody can agree which end is the tap. The fire spreads.",
            "mild_failure": "Plenty of water, mostly on you.",
            "mild_success": "A bit late, but it works.",
            "success": "Hand to hand, bucket to bucket. The fire never stood a chance.",
            "critical_success": "The street puts it out and stays to repaint.",
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["-disaster_fire"],
            },
            "failure_sets": {
                "flags": ["spread_fire"],
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Let them take over",
            "description": "They've clearly done this before.",
            "critical_failure": "They haven't done this before.",
            "failure": "They argue over whose bucket is whose. The fire spreads.",
            "mild_failure": "They bring advice.",
            "mild_success": "They manage it while you make tea.",
            "success": "Calm, quick and wet. The fire is out.",
            "critical_success": "It turns out half the street are retired firefighters.",
            "checks": {
                "happiness": 1,
            },
            "sets": {
                "flags": ["-disaster_fire"],
            },
            "failure_sets": {
                "flags": ["spread_fire"],
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
