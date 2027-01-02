# The Last Ninety-Nine

EVENT = {
    "id": "wx_ice_cream_shortage",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Last Ice Cream",
    "description": "In a heatwave nobody saw coming, the ice cream van has only one ice cream with a flake left. The queue is long, sticky and not in a forgiving mood.",
    "options": [
        {
            "label": "Buy it and eat it slowly",
            "description": "Eye contact with everyone.",
            "critical_success": "It's the finest thing you have ever tasted. You'll be telling people about it at ninety.",
            "success": "Cold, creamy and worth every envious look.",
            "mild_success": "Half of it goes down your sleeve.",
            "mild_failure": "The flake falls out on the first lick.",
            "failure": "The whole thing slides off the cone onto the hot tarmac.",
            "critical_failure": "A gull takes the ice cream, the cone and your change.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+L",
                "money": "-XS",
            },
            "failure_effects": {
                "happiness": "-M",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
            "critical_success_effects": {
                "stress": "-L",
            },
        },
        {
            "label": "Give it to the hottest person",
            "description": "A very kind thing to do in a heatwave.",
            "critical_success": "The hottest person turns out to own the van. Free ice cream for you until the weather breaks and a bag of takings for helping out.",
            "success": "The queue applauds. Someone presses a cold can into your hand.",
            "mild_success": "They take it and look as if they expected it.",
            "mild_failure": "They'd wanted a lolly.",
            "failure": "You pick the wrong person and the right one is very angry.",
            "critical_failure": "You pass out from your own generosity and come round under a golf umbrella.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Hop in the van and help",
            "description": "There must be more in there.",
            "critical_success": "You find a secret tub, serve the whole queue and share a big pile of money.",
            "success": "You're a natural with the scoop, and get a share.",
            "mild_success": "You serve a few and melt a bit.",
            "mild_failure": "You play the chimes by mistake, continuously.",
            "failure": "The van drives off with you in it.",
            "critical_failure": "You leave the freezer open. The loss comes out of your pocket.",
            "checks": {
                "intelligence": 1,
                "fitness": 1,
            },
            "effects": {
                "social": "+S",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-L",
            },
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "job_chime_tester", "outcome": "win"}]},
                    "success": "You tested the chimes for the driver's cousin, so you're family. A natural with the scoop, and you get a share.",
                    "mild_failure": "You show off your skill with the chimes, without stopping.",
                },
            ],
        },
    ],
}
