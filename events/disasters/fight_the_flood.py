# Dealing with a spreading flood (data/disasters.py).

EVENT = {
    "id": "disaster_fight_the_flood",
    "title": "The Water Is Rising",
    "description": (
        "The flood is still going. There's a duck in the hallway. You don't know where "
        "it came from. Your slippers floated off two days ago and you've seen them "
        "go past the window twice since.\n\n"
        "Every night you leave it, it'll get further."
    ),
    "conditions": {"flags": ["disaster_flood"]},
    "no_tokens": True,
    "options": [
        {
            "label": "Pay for an emergency plumber",
            "description": "The expensive kind, with a van and a pump.",
            "critical_success": "The plumber arrives with a pump the size of a car and the house is dry by teatime. She even rescues the slippers. The flood is over.",
            "success": "The pump works overnight. By morning, the flood is gone. The duck is not.",
            "mild_success": "The water goes down, slowly, and so does your bank balance. The flood is over.",
            "mild_failure": "The pump breaks. The plumber shrugs and charges you anyway. The water keeps rising.",
            "failure": "The plumber's van floats away. The water keeps rising.",
            "critical_failure": "The plumber floods the bathroom upstairs too, somehow. It's spreading.",
            "checks": {"social": 1},
            "effects": {"money": "-L", "stress": "-L"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-disaster_flood"]},
            "failure_sets": {"flags": ["spread_flood"]},
        },
        {
            "label": "Bail it out with a bucket",
            "text_variants": [
                {
                    "conditions": {
                        "form": "vampire",
                    },
                    "critical_failure": "The water is running, so you can't cross it, until you fall in. Vampires and running water don't mix. You're gone before the bucket stops bobbing.",
                    "failure": "Running water, in your own hallway. You can't cross it to reach the back door, so you bail from one side. It's spreading.",
                    "success": "You can't cross running water, so you bail until it stops running and then stroll across. The flood is over.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_washing_line_rain",
                                "option": "let_it_rain",
                                "outcome": "loss",
                            },
                        ],
                    },
                    "success": "The weather beat you once before and ruined your washing. Not this time. You bail all night. The flood is over.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "disaster_start_dripping_pipe",
                                "option": "put_a_bucket_under_it_and_forget_about_it",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "The same bucket, older and wiser, with you actually holding it this time. The flood is over.",
                    "failure": "The same bucket. It failed you once. The water rises faster.",
                },
            ],
            "description": "One bucket at a time. All night.",
            "critical_success": "You bail with superhuman speed. By dawn the floor is dry and your arms are enormous. The flood is over.",
            "success": "A long, wet night of bailing. But it's done. The flood is over.",
            "mild_success": "You bail until you drop. The water's mostly gone. Good enough: the flood is over.",
            "mild_failure": "You bail it out of the window. It comes back in through the door.",
            "failure": "You bail for hours. The water rises faster. It's spreading.",
            "critical_failure": "You slip, the bucket lands on your head and down you go into the hallway, which is deeper than it should be. The duck has the house to itself.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "stress": "-M"},
            "failure_effects": {"health": "-M"},
            "sets": {"flags": ["-disaster_flood"]},
            "failure_sets": {"flags": ["spread_flood"]},
            "money_lost": {"critical_failure": "-S"},
            "deadly": "Bailed their own hallway and went down with the slippers",
        },
        {
            "label": "Enjoy living on a lake",
            "key": "embrace_the_lake_life",
            "description": "Buy a dinghy. Name the duck.",
            "critical_success": "You buy a dinghy, name the duck Captain, and row to the kettle. It's honestly lovely, and the water drains away on its own.",
            "success": "Life on the water is fun for a day, then the water drains away by itself. The flood is over.",
            "mild_success": "You row around the house until the water goes down. The flood is over.",
            "mild_failure": "The dinghy sinks. The water doesn't go anywhere.",
            "failure": "The duck takes the dinghy. The water keeps rising.",
            "critical_failure": "The duck brings friends. Lots of friends. The water rises.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-disaster_flood"]},
            "failure_sets": {"flags": ["spread_flood"]},
            "money_lost": {"mild_failure": "-XS", "critical_success": "-S"},
        },
        {
            "label": "Ask the frogs for help",
            "description": "They know water.",
            "critical_failure": "The frogs declare your house an independent wetland. The water rises to meet the paperwork.",
            "failure": "The frogs love it so much that they invite their relatives and open another tap.",
            "mild_failure": "A committee of frogs argues about drains until your sofa floats.",
            "mild_success": "They form a chain with acorn cups. Slow, but the flood is over.",
            "success": "Two hundred frogs drink, splash and carry it off. The flood is over.",
            "critical_success": "The frogs drain the lot and hand you a coin purse that was lost in your pipes in 1974. Dry at last.",
            "checks": {
                "social": 1,
            },
            "money_gained": {"critical_success": "+XS"},
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "rep": {
                    "frogs": {
                        "min": 3,
                    },
                },
            },
            "sets": {
                "flags": [
                    "-disaster_flood",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_flood",
                ],
            },
        },
        {
            "label": "Swim down and save the good stuff",
            "description": "Everyone else needs to breathe. You don't.",
            "critical_failure": "You get your gills caught on the stair rail and watch your photo albums drift past. The water rises.",
            "failure": "You find the stairs, the sofa and no sign of the plug. The water keeps rising.",
            "mild_failure": "You save one wellington. Not a pair. The water keeps rising.",
            "mild_success": "You bring up the photo albums and find the leak on the way. The flood is over.",
            "success": "You swim from room to room, rescue everything you love and turn off the main water tap underwater. The flood is over.",
            "critical_success": "You rescue the lot, fix the pipe and find an earring you lost years ago. All that swimming leaves you fitter and healthier than you've felt in years. The flood is over.",
            "conditions": {
                "flags": ["mut_gills"],
            },
            "difficulty": "easy",
            "checks": {
                "fitness": 1,
            },
            "critical_success_effects": {"health": 40},
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": ["-disaster_flood"],
            },
            "failure_sets": {
                "flags": ["spread_flood"],
            },
        },
        {
            "label": "Catch the car as it floats past",
            "description": "It's coming by the window. Get in or wave goodbye.",
            "critical_failure": "You get in as it sinks.",
            "failure": "You wave goodbye from the window. The water keeps rising.",
            "mild_failure": "You get in, and it takes you round the garden and back.",
            "mild_success": "You paddle it to the drain and pull out whatever's blocking it.",
            "success": "You start it, somehow, and its exhaust blows the water out of the hall.",
            "critical_success": "The car makes a magnificent boat. You tow the flood clean out of the street.",
            "conditions": {
                "flags": ["item_car"],
                "experiences": ["driving"],
            },
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "flags": ["-disaster_flood"],
            },
            "failure_sets": {
                "flags": ["spread_flood"],
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Have a word with whatever's swimming about",
            "description": "Gills help. Someone down there knows where the leak is.",
            "critical_failure": "It's an eel and it takes offence.",
            "failure": "You chat for an hour about pond weed. The water rises.",
            "mild_failure": "It knows nothing, but it's lovely company.",
            "mild_success": "A small fish points you to the leak.",
            "success": "A carp leads you straight to the pipe and you stop the flood.",
            "critical_success": "Every fish in the house lines up and drinks it dry, more or less.",
            "conditions": {
                "flags": ["mut_gills"],
            },
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["-disaster_flood"],
            },
            "failure_sets": {
                "flags": ["spread_flood"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
