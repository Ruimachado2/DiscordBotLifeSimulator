# Thimbledown: jousting on beetles.

EVENT = {
    "id": "thimbledown_beetle_joust",
    "title": "The Beetle Joust",
    "forms": ["miniature"],
    "place": "thimbledown",
    "description": "It's the yearly joust: riders on stag beetles, cotton bud spears and a jar of brass buttons for the winner. Somebody has already saddled a beetle for you.",
    "options": [
        {
            "label": "Ride in the joust",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thimbledown_beetle_joust",
                                "option": "ride_in_the_joust",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "You came back for another go and won. The buttons are yours.",
                },
            ],
            "description": "How hard can a beetle be?",
            "critical_success": "You unseat the champion with one perfect poke and win the whole jar.",
            "success": "A glorious charge. The buttons are yours.",
            "mild_success": "You stay on, come second and win a small button for trying.",
            "mild_failure": "Your beetle stops for a snack.",
            "failure": "You're knocked into a puddle in front of everyone.",
            "deadly": "Flown over the garden fence on a jousting beetle and into a bird bath",
            "critical_failure": "Your beetle opens its wings, takes you over the fence and back, screaming, and then lets go over the bird bath. To you it is a very large sea.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": -20},
            "sets": {"flags": ["pocket_buttons"]},
        },
        {
            "label": "Take bets",
            "description": "Buttons on the nose.",
            "critical_success": "The outsider wins, as only you predicted. You leave clinking.",
            "success": "A tidy profit in buttons.",
            "mild_success": "You break even, plus one.",
            "mild_failure": "Nobody will bet with a stranger.",
            "failure": "You pay out more than you took and lose your best petal shirt.",
            "critical_failure": "The mayor shuts you down, bottle top pointed firmly at you.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"flags": ["pocket_buttons"]},
        },
        {
            "label": "Cheer from a toadstool",
            "description": "Best seat in the house.",
            "critical_success": "Your cheering is so loud that your favourite wins, and they share the glory with you.",
            "success": "A wonderful afternoon of beetles.",
            "mild_success": "You see most of it past a dandelion.",
            "mild_failure": "The toadstool is damp.",
            "failure": "The toadstool collapses.",
            "critical_failure": "A runaway beetle ploughs into your seat.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Ride Gerald instead",
            "description": "The rules say 'a steed'. They don't say which.",
            "critical_failure": "Gerald sits down in the middle of the jousting field and the beetles ride over you both.",
            "failure": "Gerald goes for the refreshment stall, with you attached.",
            "mild_failure": "The judges rule that a hamster isn't a beetle, after you've already lost.",
            "mild_success": "You come second on a hamster, while the beetles lodge a complaint.",
            "success": "Gerald flattens the field. The complaint is noted and the buttons are yours.",
            "critical_success": "The champion's beetle takes one look at Gerald and lies down. You're legends.",
            "conditions": {
                "cast": {
                    "hamster": {
                        "min": 1,
                    },
                },
            },
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "failure_effects": {
                "health": -15,
            },
            "sets": {
                "flags": ["pocket_buttons"],
            },
        },
    ],
}
