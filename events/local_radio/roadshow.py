# The Roadshow Arrives

EVENT = {
    "id": "radio_roadshow",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Roadshow Arrives",
    "description": "The Puddle FM Roadshow, which is a van with one speaker, has parked by the war memorial and is looking for contestants.",
    "options": [
        {
            "label": "Enter Guess the Weight of the Ham",
            "description": "Lift nothing. Look hard.",
            "critical_success": "You're right to the gram. The ham is yours and the crowd carries it home behind you.",
            "success": "Close enough to win. A very large ham.",
            "mild_success": "Second place: a smaller, sadder ham.",
            "mild_failure": "You guess the weight of a horse.",
            "failure": "You pick up the ham, which is against the rules, and there's booing.",
            "critical_failure": "You drop the ham in the fountain and are asked to pay for it.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "health": "+XS",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Join the welly throwing",
            "description": "Aim away from the van.",
            "critical_success": "Your welly clears the memorial, the chemist and the parish boundary. The crowd goes wild.",
            "success": "A magnificent throw and a rosette.",
            "mild_success": "A respectable throw, slightly sideways.",
            "mild_failure": "The welly goes straight up and comes straight down.",
            "failure": "You hit the van's only speaker.",
            "critical_failure": "The welly lands on the mayor's hat during a live link.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "health": "-XS",
                "stress": "+S",
            },
            "failure_sets": {
                "rep": {
                    "council": "-1",
                },
            },
            "critical_success_sets": {
                "flags": ["mood_pumped"],
            },
        },
        {
            "label": "Heckle from the chip stand",
            "description": "With your mouth full.",
            "critical_success": "Your heckles are so good that you're invited up to co-host.",
            "success": "The crowd loves it. So does the man with the van.",
            "mild_success": "One good line, then you choke slightly.",
            "mild_failure": "The presenter has a comeback ready.",
            "failure": "He has several, and a microphone.",
            "critical_failure": "He spends the rest of the broadcast describing your coat.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "conditions": {
                "personality": {
                    "outgoing": {
                        "min": 1,
                    },
                },
            },
        },
        {
            "label": "Offer to drive the van",
            "description": "You have the licence for it.",
            "critical_success": "You take the roadshow on a triumphant tour of three villages and are paid handsomely.",
            "success": "Smooth driving. They slip you something for your trouble.",
            "mild_success": "You get there, though the speaker falls off once.",
            "mild_failure": "You stall in the middle of the precinct with the jingle playing.",
            "failure": "You reverse into a bollard.",
            "critical_failure": "You drive off with the presenter still on the pavement, live.",
            "conditions": {
                "experiences": ["driving"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "+S",
            },
            "money_lost": {
                "failure": "-S",
            },
        },
    ],
}
