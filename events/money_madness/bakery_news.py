# News for shareholders.

EVENT = {
    "id": "money_bakery_meeting",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "invest_bakery",
        ],
    },
    "weight": 0.6,
    "title": "The Shareholders' Meeting",
    "description": "The bakery you part own is holding its annual meeting, in the back, between the ovens. The item on the agenda is a lavender and onion loaf.",
    "options": [
        {
            "label": "Vote for the new loaf",
            "description": "Be brave.",
            "critical_success": "Coaches arrive for it. The dividend is enormous.",
            "success": "A hit. There's a special dividend.",
            "mild_success": "It does modestly well, and you're given a discount.",
            "mild_failure": "It sells to one man, daily.",
            "failure": "Nobody buys it. You eat the stock.",
            "critical_failure": "It clears the shop for a week.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_gained": {
                "success": "+M",
                "critical_success": "+L",
            },
        },
        {
            "label": "Vote it down",
            "description": "Protect the sausage roll.",
            "critical_success": "You're made chair, which comes with unlimited rolls.",
            "success": "The meeting applauds your leadership.",
            "mild_success": "The sensible choice wins. Biscuits are served.",
            "mild_failure": "It's voted down, narrowly and bitterly.",
            "failure": "The baker doesn't speak to you for weeks.",
            "critical_failure": "The baker weeps into the dough and you're sent to comfort him.",
            "effects": {
                "social": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Just eat the samples",
            "description": "You're an owner.",
            "critical_success": "You discover a new bun and they pay you for the idea.",
            "success": "You've never had better value from anything.",
            "mild_success": "A pleasant, crumbly afternoon.",
            "mild_failure": "The samples run out on your turn.",
            "failure": "Indigestion, the whole afternoon.",
            "critical_failure": "You eat the prototype oven gloves by mistake.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
    ],
}
