# What the Gale Brought

EVENT = {
    "id": "wx_gale_delivery",
    "title": "What the Gale Brought",
    "description": "Last night's gale has left a full-sized garden shed on your front path. It isn't yours. It has a padlock, a window box and a light on.",
    "options": [
        {
            "label": "Knock",
            "description": "Politely.",
            "critical_success": "An old man opens the door, delighted with the view, and pays a month's rent for the spot in advance.",
            "success": "He apologises, gives you a marrow and moves along by lunchtime.",
            "mild_success": "He promises to go at the next good wind.",
            "mild_failure": "Nobody answers, but the light goes off.",
            "failure": "He invites you in and talks about wood paint for six hours.",
            "critical_failure": "He claims you've moved his shed and sends for the council.",
            "effects": {
                "social": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "standing": {
                "critical_failure": {
                    "council": "-1",
                },
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Push it back where it came from",
            "description": "Shoulder to the wood.",
            "critical_success": "You roll it home on broom handles to a hero's welcome and a fat reward.",
            "success": "It slides off down the road, more or less the right way.",
            "mild_success": "You move it as far as your neighbour's gate.",
            "mild_failure": "It doesn't move at all.",
            "failure": "You put your back out against the door.",
            "critical_failure": "It goes, fast, downhill, through the allotments, and the bill for the marrows is enormous.",
            "effects": {
                "fitness": "+M",
            },
            "failure_effects": {
                "health": -25,
                "stress": 15,
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {"critical_failure": -250},
            "standing": {
                "mild_success": {
                    "neighbours": "-1",
                },
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Keep it for yourself",
            "key": "claim_it_as_salvage",
            "description": "You found it, so it's yours.",
            "critical_success": "Nobody ever asks, and inside is a tin of savings marked 'whoever'.",
            "success": "You now have a very good shed.",
            "mild_success": "You get the shed, minus the window box.",
            "mild_failure": "The next gale takes it, along with your dustbin.",
            "failure": "The owner turns up with a receipt and in a very bad mood.",
            "critical_failure": "The owner is a goose, and the goose wants rent for all the time you've had it.",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "happiness": "-S",
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "standing": {
                "critical_failure": {
                    "geese": "-2",
                },
            },
            "conduct": "selfish",
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Ignore it and use the back way",
            "description": "It may leave.",
            "critical_success": "The next gust lifts it away and drops a few banknotes where it stood.",
            "success": "It's gone by morning.",
            "mild_success": "It's gone, leaving the padlock.",
            "mild_failure": "It's still there on Friday.",
            "failure": "Someone else moves into it.",
            "critical_failure": "A second shed lands on the first. You were between them. The owner of neither comes forward.",
            "deadly": "Hit by a second shed on the way to the back door",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": 15,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
