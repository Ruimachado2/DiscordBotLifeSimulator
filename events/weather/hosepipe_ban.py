# Day Nine Without a Hosepipe

EVENT = {
    "id": "wx_hosepipe_ban",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Day Nine Without a Hosepipe",
    "description": "Day nine of the hosepipe ban. {neighbour} has been seen at the fence at midnight, looking at a very green lawn that is not theirs, and then at yours.\n\nThe council has put up posters.",
    "conditions": {
        "cast": {
            "neighbour": "met",
        },
    },
    "options": [
        {
            "label": "Water secretly by moonlight",
            "description": "With a teapot.",
            "critical_success": "Yours becomes the only green lawn in the county and nobody can prove a thing. Tourists come.",
            "success": "A healthy lawn and a clean record.",
            "mild_success": "A patchy lawn, and a sore back.",
            "mild_failure": "{neighbour} coughs loudly from the hedge every time you pour.",
            "failure": "A council officer pops up from behind the water butt and writes out a fine.",
            "critical_failure": "You're caught, photographed and made the face of the next poster.",
            "checks": {
                "stress": -1,
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-M",
            },
            "failure_sets": {
                "rep": {
                    "council": "-1",
                },
            },
        },
        {
            "label": "Report the green lawns",
            "description": "Civic duty.",
            "critical_success": "The council is so grateful it sends a commendation and something off your rates.",
            "success": "Your report is logged, stamped and admired.",
            "mild_success": "Your report is logged under 'gossip'.",
            "mild_failure": "They send round someone to inspect your lawn first.",
            "failure": "{neighbour} finds your name on the form.",
            "critical_failure": "You report a lawn that turns out to be carpet. You're the talk of the close.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "sets": {
                "rep": {
                    "council": "+1",
                    "neighbours": "-1",
                },
            },
            "failure_sets": {
                "cast": {
                    "neighbour": "-1",
                },
            },
        },
        {
            "label": "Share your washing-up water",
            "description": "All in it together.",
            "critical_success": "{neighbour} is moved to tears and the whole close starts a bucket brigade in your honour.",
            "success": "{neighbour} thanks you warmly and brings round a jug of squash.",
            "mild_success": "{neighbour} takes it, sniffs it and says it'll do.",
            "mild_failure": "It's mostly gravy. The flies arrive.",
            "failure": "You trip and empty the bowl over {neighbour}'s sandals.",
            "critical_failure": "Something in your washing-up water kills the prize begonia.",
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
            "sets": {
                "cast": {
                    "neighbour": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "neighbour": "-1",
                },
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
    ],
}
