# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sport_custard_maker [sports_and_competitions/custard_maker.py]: judge_the_custard on mild failure (in 2 to 8 days)
# --- End of story links ---

# The Custard Lake Crossing

EVENT = {
    "id": "sport_custard_crossing",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Custard Lake Crossing",
    "description": (
        "Once a year, the village pond is drained and refilled with warm "
        "custard for the Custard Lake Crossing: swim 200 metres, ring the "
        "bell, get out before it sets.\n\n"
        "The lifeguard is holding a very long spoon. It does not look like enough spoon."
    ),
    "options": [
        {
            "label": "Swim the full crossing",
            "description": "Front crawl through dessert.",
            "critical_success": "You glide through the custard like a dolphin made of pudding and ring the bell twice. The village names a trifle after you.",
            "success": "You fight your way across, ring the bell and are pulled out while everyone cheers. You smell of vanilla for a fortnight. Worth it.",
            "mild_success": "You make it, slowly, doing a stroke best described as 'stirring'. Someone has to pull you up the bank.",
            "mild_failure": "Halfway across the custard thickens and you have to be rescued by the spoon. You keep the swimming cap as a souvenir.",
            "failure": "The custard sets with you in the middle. Firefighters free you with ladles four hours later.",
            "critical_failure": "A skin forms over the whole lake with you underneath it. You surface three days later as a minor religious figure.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "fitness": "+S"},
            "failure_effects": {"health": -30, "happiness": "-S"},
            "deadly": "Drowned in custard, which honestly is how they'd have wanted it",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_cheese_trip",
                                "option": "lean_over_for_a_better_look",
                                "outcome": "big_loss",
                            }
                        ]
                    },
                    "success": "You've been waist-deep in whey, so custard does not scare you. You ring the bell, everyone cheers and you smell of vanilla for a fortnight.",
                    "mild_success": "You get across calmly, like someone who's been in a vat before.",
                    "failure": "It's the cheese factory all over again, only sweeter. The custard sets with you in the middle.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_galas_length",
                                "option": "swim_all_forty",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'Forty lengths? Try it in pudding,' they said. You do, ring the bell and are pulled out while everyone cheers.",
                    "failure": "The sponsored swim was in water. The custard sets with you in the middle and firefighters free you with ladles.",
                },
            ],
        },
        {
            "label": "Do the paddle-board race",
            "description": "Stay on top of the custard. Stay mostly dry.",
            "critical_success": "You stand on the custard so gracefully the crowd suspects witchcraft. First place and a lifetime supply of crumble.",
            "success": "You paddle across without falling in once. Smug, sticky and victorious.",
            "mild_success": "You fall in twice but finish. Your paddle is now mostly custard.",
            "mild_failure": "The board gets stuck. You paddle very hard and go nowhere, which feels very sad.",
            "failure": "You fall in, lose the board and have to doggy-paddle back to the bank, crying vanilla tears.",
            "critical_failure": "A swan claims your board as its own and pushes you in. The swan wins the race.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-S"},
            "sets": {"flags": ["mood_smug"]},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Judge the custard",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sport_custard_maker",
                                "option": "lie_beautifully",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "The custard maker, speaking to you again, saves you the first spoonful. It is the best job you will ever have.",
                    "failure": "The custard maker keeps refilling your bowl until you can't move. Somebody mistakes you for a swimmer and throws you in.",
                },
            ],
            "description": "Somebody has to check the consistency.",
            "critical_success": "Your scoring is so precise that the Custard Board offers you a seat for life. Your first ruling: more nutmeg.",
            "success": "You spend the day tasting custard with a clipboard. It is the best job you will ever have.",
            "mild_success": "Lovely, if filling. You have to lie down behind the marquee for an hour.",
            "mild_failure": "You say the custard is 'a bit lumpy'. The custard maker hasn't spoken to you since.",
            "failure": "You eat so much custard you can't move and are mistaken for one of the swimmers. Somebody throws you in.",
            "critical_failure": "You accidentally declare the lake undrinkable on local radio. A custard riot follows. You hide in a bin.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Stay well back",
            "description": "Custard is for eating, not for dying in.",
            "critical_success": "From a safe distance, you catch a flying bell that would have hit Mayor {mayor}. You're thanked with a cake.",
            "success": "A relaxing afternoon watching neighbours splash around in pudding. Pure joy.",
            "mild_success": "Nice day out, though the wind blows custard on your shoes.",
            "mild_failure": "A swimmer climbs out, shakes like a dog, and coats you entirely. Close enough to swimming.",
            "failure": "You slip on a puddle of custard by the snack van and land on a trestle table of scones.",
            "critical_failure": "The bank gives way and you slide into the lake anyway, holding a hot dog. You are disqualified from a race you didn't enter.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "standing": {"critical_success": {"council": "+1"}},
        },
    ],
}
