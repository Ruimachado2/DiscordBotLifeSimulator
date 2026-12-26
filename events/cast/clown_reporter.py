# Gary is sure the clown is a government camera.

EVENT = {
    "id": "cast_clown_reporter",
    "title": "Who's Watching Whom?",
    "description": "{reporter} the reporter has found {clown}. 'Government camera,' he says, breathless, holding a screwdriver. The clown is on the shelf. A moment ago it was on the table.",
    "weight": 3,
    "conditions": {
        "cast": {
            "clown": "met",
            "reporter": "met",
        },
    },
    "options": [
        {
            "label": "Let him open it up",
            "description": "What's the worst that could happen?",
            "critical_failure": "The screwdriver is found in your pillow. So is the clown.",
            "failure": "Gary runs out screaming and prints that you did it.",
            "mild_failure": "He finds nothing and decides that proves it.",
            "mild_success": "He finds a lot of sawdust and leaves puzzled.",
            "success": "He goes home with the clown's little hat as evidence. The clown is back first.",
            "critical_success": "Gary takes one look inside, goes very quiet and gives up reporting for the week.",
            "checks": {
                "stress": -1,
            },
            "failure_sets": {
                "cast": {
                    "clown": "-1",
                },
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Defend the clown",
            "description": "It's family now. Sort of.",
            "critical_failure": "Gary prints that you're its handler. The clown seems to agree.",
            "failure": "He says that's what a handler would say.",
            "mild_failure": "He leaves, but keeps watching from the bin.",
            "mild_success": "He backs off, for today.",
            "success": "You talk him out of it. The clown is found facing him, approvingly.",
            "critical_success": "Gary apologises to the clown. There's a flower on your pillow in the morning.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "cast": {
                    "clown": "+1",
                },
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
    ],
}
