# The Llama on the Roof

EVENT = {
    "id": "neighbour_roof_llama",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Llama on the Roof",
    "description": (
        "Your neighbour's llama, Professor Fluff, is on your roof. Nobody "
        "knows how it got there. It's eating your satellite dish and "
        "looking down at the street with great disdain.\n\n"
        "The neighbour is in the garden with a bucket of carrots, shouting "
        "'Professor! PROFESSOR!' Nobody else seems surprised."
    ),
    "options": [
        {
            "label": "Climb up and get it",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_borrowed_ladder",
                                "option": "accept_the_new_ladder",
                                "outcome": ["mild_failure", "win"],
                            }
                        ]
                    },
                    "success": "Up you go on Kevin, the ladder that isn't yours, which is just long enough. The neighbour hugs you. So does the llama.",
                    "failure": "The llama headbutts Kevin. You go down the quick way, into the hedge, and Kevin seems to blame you.",
                }
            ],
            "description": "Ladder, carrots, courage.",
            "critical_success": "You and the Professor share a quiet moment on the roof, watching the sunset. Then it climbs down on its own, and you get a round of applause.",
            "success": "You coax it down with a carrot and some gentle humming. The neighbour hugs you. So does the llama.",
            "mild_success": "You get the llama down. It spits on you on the way, as a thank-you.",
            "mild_failure": "You get on the roof. The llama gets off the roof. You're now the one who's stuck.",
            "failure": "The llama headbutts the ladder. You go down the quick way, into the hedge.",
            "critical_failure": "The llama gives you one long look, then nudges you off the roof with its nose.",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Pushed off a roof by a llama called Professor Fluff",
        },
        {
            "label": "Call the fire brigade",
            "description": "This is what they're for. Isn't it?",
            "critical_success": "The firefighters rescue the llama and stay for tea. They make you an honorary member of the watch, helmet and all.",
            "success": "The fire brigade gets the llama down. The street claps. It's in the local paper and you're in the photo.",
            "mild_success": "They get it down, but tell you off for 'wasting their time with llamas'. Again.",
            "mild_failure": "The fire engine's ladder gets the llama down, then it climbs straight back up. Twice.",
            "failure": "The llama spits on every firefighter. They leave in a huff, and the llama stays.",
            "critical_failure": "The llama steals the fire engine. It's later seen on the motorway. You're asked to fill in a form.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "+S"},
        },
        {
            "label": "Leave it there",
            "description": "It looks happy. It's a feature now.",
            "critical_success": "Professor Fluff becomes a local landmark. Tourists come to photograph your house, and some of them tip.",
            "success": "The llama is weirdly peaceful company. Your roof gets a little bit famous.",
            "mild_success": "The llama comes down by itself after three days. It's left you a present in the guttering.",
            "mild_failure": "Your television stops working. The llama ate the aerial and now gets better reception than you.",
            "failure": "The llama brings a friend. There are now two llamas on your roof and they've started a family.",
            "critical_failure": "Your roof caves in from the weight. The llama lands on your sofa and refuses to leave.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"money": "-M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Charge the neighbour rent for the llama",
            "description": "It's your roof. Rates apply.",
            "critical_success": "The neighbour pays a year upfront and throws in llama wool jumpers. You've never been warmer, or richer.",
            "success": "The neighbour pays a fair price, grumbling. The llama seems pleased to be a tenant.",
            "mild_success": "The neighbour pays you in carrots. Lots of carrots.",
            "mild_failure": "The neighbour says the llama is 'its own person' and you need to ask it directly.",
            "failure": "The neighbour bills you back for the llama's 'emotional distress'. It's a big number.",
            "critical_failure": "The neighbour takes you to court. The llama gives evidence. You lose.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
        },
        {
            "label": "Hum the low note at him",
            "key": "member_hum_him_down",
            "description": "The flock taught you. It works on most llamas.",
            "conditions": {"flags": ["member_cult"]},
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "critical_success": "Professor Fluff comes straight down, folds himself up at your feet and won't be parted from the hum. The street applauds.",
            "success": "Three bars in, the Professor picks his way down to listen.",
            "mild_success": "He comes down as far as the porch roof and you lift him the rest.",
            "mild_failure": "He hums back, and stays put to do it.",
            "failure": "Wrong note. He turns round and shows you his back end.",
            "critical_failure": "He takes such offence at your hum that he eats the chimney cowl.",
        },
    ],
}
