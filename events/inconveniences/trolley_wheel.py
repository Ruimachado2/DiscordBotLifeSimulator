# One bad wheel.

EVENT = {
    "id": "small_trolley_wheel",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "weight": 1.5,
    "title": "Left, Always Left",
    "description": "Your trolley only goes left. You wanted bread. You're in the pet aisle for the third time.",
    "options": [
        {
            "label": "Wrestle it straight",
            "description": "Show it who's boss.",
            "critical_failure": "It wins, taking out a tower of toilet rolls with you inside.",
            "failure": "You pull something in your back. The trolley feels nothing.",
            "mild_failure": "You get to the bread, sideways.",
            "mild_success": "Straight-ish, with a lot of grunting.",
            "success": "You master it. Shoppers ask you to train theirs.",
            "critical_success": "You fix the wheel with one kick and the manager gives you a voucher.",
            "effects": {
                "fitness": "+S",
                "happiness": "+S",
            },
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "health": "-XS",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Plan a route of left turns",
            "description": "Work with it.",
            "critical_failure": "You're in there until closing, then until opening.",
            "failure": "Your map has a flaw. It's called the cheese counter.",
            "mild_failure": "You get everything but the bread, the one thing you came for.",
            "mild_success": "Three laps and you're done.",
            "success": "A perfect spiral. In and out in minutes.",
            "critical_success": "Your route is so good the shop rearranges itself to match.",
            "effects": {
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Abandon it and use your arms",
            "description": "How much can one person carry?",
            "critical_failure": "Forty items, one sneeze. You pay for the eggs.",
            "failure": "You drop the yoghurt. All of it.",
            "mild_failure": "You make it with a tin under your chin.",
            "mild_success": "A wobbly but complete shop, and no impulse buys.",
            "success": "You carry the lot like a waiter.",
            "critical_success": "A small child calls you a hero. You've never felt taller.",
            "effects": {
                "happiness": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
                "failure": "-XS",
            },
        },
    ],
}
