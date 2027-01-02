# The Prom Limo

EVENT = {
    "id": "date_prom_limo",
    "stages": ["teen"],
    "conditions": {"partner": "single"},
    "once": True,
    "title": "The Prom Limo",
    "description": (
        "You've got a date to the prom! Your uncle has kindly offered to "
        "provide a limo.\n\n"
        "The limo is a combine harvester with a disco ball taped to it. "
        "Your uncle is wearing a bow tie on his overalls. Your date is "
        "standing at their gate, very still."
    ),
    "options": [
        {
            "label": "Arrive in style",
            "description": "Be proud. Wave at everyone from the cab.",
            "critical_success": "You roll up to the prom like royalty. Everyone cheers. You and your date are crowned king and queen of the prom and start dating.",
            "success": "The harvester is the talk of the prom. Your date loves the attention. You start dating.",
            "mild_success": "You arrive a bit late and covered in straw, but your date is laughing. They agree to go out again.",
            "mild_failure": "The harvester gets stuck in the school gate. You arrive on foot, with straw in your hair, and your date dances with someone else.",
            "failure": "The harvester harvests the school's prize flowerbeds on the way in. The headteacher sends you home.",
            "critical_failure": "The disco ball falls off and rolls through the school hall like a giant glittery rock. Prom is cancelled. It's your fault.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Ride on the roof",
            "description": "Arms out. Wind in your hair.",
            "critical_success": "You ride the roof all the way in to roaring cheers. Your date climbs up to join you. You're a legend and a couple.",
            "success": "You ride on top of the harvester into the car park. It's the coolest thing anyone at the school has ever seen. You start dating.",
            "mild_success": "You ride the roof and arrive windswept. Your date is impressed and also slightly worried. A second date is agreed.",
            "mild_failure": "You fall off at the first roundabout. You walk the rest of the way, limping and slightly flattened.",
            "failure": "A low branch takes you off the roof and into a hedge. Your date spends the prom at the hospital with you.",
            "critical_failure": "You ride on top of the prom limo under a low bridge. Your uncle doesn't notice until he gets to the school.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -25},
            "sets": {"partner": "dating"},
            "deadly": "Surfed a prom limo under a low bridge",
        },
        {
            "label": "Get the bus instead",
            "description": "It's a bus. It's fine. It's romantic.",
            "critical_success": "The bus driver puts on love songs and the passengers cheer you on. Your date says it's the sweetest thing ever. You start dating.",
            "success": "A quiet bus ride, sharing headphones. It's lovely. You start dating.",
            "mild_success": "The bus is late and smells of chips, but you have a good laugh about it together. A second date is agreed.",
            "mild_failure": "The bus goes the wrong way. You arrive as the last song finishes and the lights come on.",
            "failure": "Your uncle follows the bus in the harvester, honking and waving, the whole way.",
            "critical_failure": "The bus breaks down. Your uncle rescues you both in the harvester. Everyone sees.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "family_hearse_lesson",
                                "option": "take_the_dual_carriageway",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "A quiet bus ride, sharing headphones. You tell them about learning to drive in a hearse, and they laugh until the next stop. You start dating.",
                    "mild_success": "The bus is fine. You find yourself taking your hat off as a hearse goes by, and have to explain.",
                    "failure": "Your uncle follows the bus in the harvester. Your dad follows your uncle in the hearse. It looks like a very cheerful funeral.",
                }
            ],
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-S"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Skip prom and go to the fair",
            "description": "The fair is in town. No dress code.",
            "critical_success": "You win your date the biggest teddy at the fair. They kiss you on the big wheel. You start dating.",
            "success": "Candyfloss, dodgems and a lot of laughing. A perfect night.",
            "mild_success": "A fun night, though you spend most of your money on a game that's obviously rigged.",
            "mild_failure": "Your date is sick on the waltzers, mostly on you.",
            "failure": "Your uncle arrives at the fair in the harvester and offers everyone rides. Your date goes with him.",
            "critical_failure": "You get stuck at the top of the big wheel for three hours. Your date tells the whole school about your snoring on Monday.",
            "checks": {"happiness": 1, "fitness": 1},
            "effects": {"happiness": "+M", "money": "-XS"},
            "critical_success_sets": {"flags": ["mood_in_love"], "partner": "dating"},
        },
        {
            "label": "Drive it yourself",
            "description": "You've got a car licence. That's almost the same thing.",
            "conditions": {"experiences": ["driving"]},
            "critical_success": "You reverse a combine harvester into one parking space, disco ball spinning. The whole prom applauds and your date kisses you by the front blades. You start dating.",
            "success": "You drive it beautifully and help your date down like royalty. You start dating.",
            "mild_success": "You get there, at four miles an hour. Your date says it was 'nice to have time to talk' and you start dating.",
            "mild_failure": "You can't find reverse and circle the school for the first hour.",
            "failure": "You clip the headteacher's car. There is now less of it.",
            "critical_failure": "You pull the wrong lever and cut the big party tent to pieces.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "sets": {"partner": "dating"},
        },
    ],
}
