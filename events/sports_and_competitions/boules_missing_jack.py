# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sport_boules_onion [sports_and_competitions/boules_onion.py]: propose_a_replacement_jack on high success (in 6 to 18 days)
# --- End of story links ---

# The Missing Jack

EVENT = {
    "id": "sport_boules_missing_jack",
    "stages": ["adult", "senior"],
    "title": "The Missing Jack",
    "description": (
        "The village boules tournament is in its final end. The small wooden jack, the one everyone aims at, has rolled into the duck pond and is slowly floating towards the middle.\n\n"
        "Both teams are staring at it. Nobody has brought a net, and a duck has already given the jack a look."
    ),
    "options": [
        {
            "label": "Wade in and fetch it",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fitness_new_year_dip",
                                "option": "swim_out_to_the_buoy_with_them",
                            }
                        ]
                    },
                    "success": "You've swum in the winter sea with the Grey Bobbles. A duck pond is a paddle. You stroll in, fetch the jack and barely notice.",
                    "mild_success": "It's nothing next to the sea, apart from what's on the bottom.",
                    "failure": "You wade in with a Grey Bobble's confidence. The sea never had this much mud.",
                }
            ],
            "description": "Roll up the trousers.",
            "critical_success": "You wade in like a hero and come out with the jack, a lost wedding ring and a round of applause. The ring's owner is in tears.",
            "success": "You fetch the jack with a bit of squelching. The village gives you a polite and damp cheer.",
            "mild_success": "You get the jack, but also a boot full of pond. It's a fair price for glory.",
            "mild_failure": "You sink to the knees and get the jack and a quarter of the pond weed.",
            "failure": "You sink in up to your waist. The ducks have never been so interested in you.",
            "critical_failure": "You fall in completely and come up with a swan on your head. The swan wants to be sorted out by a vet.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "social": "+S", "health": "-XS"},
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Propose a replacement jack",
            "description": "Anything small and round will do.",
            "critical_success": "You produce a satsuma from your coat. It is accepted by acclaim and the tournament is saved, though never again will anyone eat citrus there.",
            "success": "A pickled onion is volunteered. It is the best jack the club has ever seen.",
            "mild_success": "An old golf ball does the job, though purists mutter about the rules.",
            "mild_failure": "The replacement is a Brussels sprout. It rolls in a way no one can predict.",
            "failure": "The sprout gets stuck in the pond's edge. A discussion begins about the nature of 'near'.",
            "critical_failure": "The satsuma is squashed, the golf ball is lost and the final is called off while the committee argues.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Declare the nearest boule the winner",
            "description": "A decisive ruling.",
            "critical_success": "Everyone sees the sense of it and applauds. You are asked to be the official ruler of boules for life.",
            "success": "The ruling holds. The winners are delighted and the losers say 'fair enough' with only a little grumbling.",
            "mild_success": "Most people accept it. One man in a straw hat writes a letter.",
            "mild_failure": "The losing team asks for a measuring tape. There isn't one, so they use a shoe.",
            "failure": "The losers declare you a tyrant, and the winners declare you a hero. You go home with neither.",
            "critical_failure": "The boule you picked was actually a ball from a nearby game of bowls. Both clubs call a meeting about you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Stand and look wise",
            "description": "Nodding thoughtfully is free.",
            "critical_success": "The jack drifts back to shore all on its own. You are credited with a miracle and not asked to explain.",
            "success": "A child with a fishing net turns up and the problem is solved. You nod as if you'd planned it.",
            "mild_success": "Nothing happens for a quarter of an hour, but everyone seems to think you're doing something clever.",
            "mild_failure": "Someone asks you directly what the plan is. You say 'wait and see'.",
            "failure": "The duck eats the jack. The tournament moves to the next day.",
            "critical_failure": "The duck takes the jack away, swims off and returns with a different one, which it will not give back.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
        {
            "label": "Send {pet} in after it",
            "description": "Small, round and floating. Practically a toy.",
            "conditions": {"pets": {"min": 1}},
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "critical_failure": "{pet} comes back with a duck. The duck has the jack. Nobody is giving anything up.",
            "failure": "{pet} gets in the pond, loses interest and shakes itself dry over both teams.",
            "mild_failure": "{pet} brings back a stick, very proudly, three times.",
            "mild_success": "{pet} nudges it close enough to reach with an umbrella.",
            "success": "{pet} fetches the jack and lays it, damp, exactly where it was. The village cheers.",
            "critical_success": "{pet} fetches the jack and puts it down touching your team's boule. Nobody has the heart to argue.",
        },
    ],
}
