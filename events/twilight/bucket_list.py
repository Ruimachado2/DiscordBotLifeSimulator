# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_twilight_bucket_list [twilight/after_twilight_bucket_list.py]: put_the_list_back_in_the_drawer on a loss (in 2 to 8 days)
# --- End of story links ---

# The Bucket List
# Old age: one last wild thing. Successes tick off a bucket-list dream
# ("bucket_" flags; three of them earn Bucket List).

EVENT = {
    "id": "twilight_bucket_list",
    "stages": ["senior"],
    "weight": 3,
    "title": "The Bucket List",
    "description": (
        "Clearing out a drawer, you find a list you wrote at sixteen: "
        '"THINGS TO DO BEFORE I\'M OLD". You are, technically, old. Most '
        "of it is still undone. Item one is underlined three times.\n\n"
        "Time to cross something off."
    ),
    "options": [
        {
            "label": "Jump out of a plane",
            "description": "Strapped to a stranger called Brett.",
            "critical_success": "You whoop all the way down, land standing up and ask to go again. Brett says you're the bravest person he's ever jumped with. He cries a bit.",
            "success": "The ground rushes up, the parachute opens, and for four minutes you're sixteen again. Crossed off.",
            "mild_success": "You scream the whole way down and land in a cowpat, but you DID it. Crossed off, mostly.",
            "mild_failure": "You make it to the plane door, look down and politely decline. Brett jumps alone. You wave.",
            "failure": "The landing goes badly. Your knees will be telling this story for months.",
            "critical_failure": "The parachute opens late, the landing is a hedge, and the hedge wins.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["saucer_pilot"]},
                    "success": "You've flown a saucer, so you keep giving Brett advice. The parachute opens and for four minutes you're sixteen again. Crossed off.",
                    "mild_failure": "Without a saucer round you it feels very draughty. You politely decline at the door. Brett jumps alone.",
                    "critical_success": "You steer the parachute like a saucer and land on the exact spot you took off from. Brett asks who taught you. 'An alien,' you say, and leave it there.",
                },
            ],
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "money": "-M", "stress": "+S"},
            "failure_effects": {"health": -25},
            "sets": {"flags": ["bucket_skydive"]},
            "deadly": "Skydived at a great age. The landing was less great",
        },
        {
            "label": "Take a road trip",
            "conditions": {"experiences": ["driving"]},
            "description": "No map, no plan, one old hire car.",
            "critical_success": "Two weeks, nine countries, and one stray dog who sits in the front seat the whole way. You come home tanned, happy and slightly famous on a ferry.",
            "success": "You drive to the coast, eat chips on a wall and watch the sun go down. Some things don't need to be complicated.",
            "mild_success": "The car breaks down twice, but the mechanic makes excellent tea. It still counts.",
            "mild_failure": "You get lost in a one-way system for six hours and end up at home again.",
            "failure": "The car dies in a lay-by. You spend the trip in a lay-by café that only does beans.",
            "critical_failure": "The hire car is stolen at the first services, with your teeth in the glovebox.",
            "checks": {"happiness": 1, "social": 1},
            "money_lost": {"critical_failure": "-M", "failure": "-S", "mild_success": "-S"},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["bucket_road_trip"]},
        },
        {
            "label": "Get a tattoo",
            "key": "get_your_first_tattoo",
            "description": "Something meaningful. Or an anchor.",
            "critical_success": "A tiny swallow on your wrist. The artist says it's the best she's done all year, and the neighbours think you're the coolest person alive.",
            "success": "An anchor on your arm. You don't sail, but that's not the point.",
            "mild_success": "You get scared halfway. You now have half an anchor. It looks like a fork. You love it anyway.",
            "mild_failure": "The tattoo says MUM. You meant to get it for your own mum, but people keep thinking you're boasting.",
            "failure": "The artist spells your own name wrong. You now answer to it out of politeness.",
            "critical_failure": "You fall asleep in the chair and wake up with a huge heron all over your back. You did not ask for the heron.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "money": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
            "sets": {"flags": ["bucket_tattoo"]},
        },
        {
            "label": "Put the list back in the drawer",
            "description": "Maybe next year.",
            "critical_success": "You realise you've done far better things than anything on that list. You frame it anyway and laugh every time you walk past.",
            "success": "You make a cup of tea and feel perfectly content. Lists are for young people.",
            "mild_success": "You put it away. It whispers to you a bit at night, but mostly you sleep fine.",
            "mild_failure": "You can't stop thinking about the list. Item one stares at you from the drawer.",
            "failure": "You dream about the list every night for a week. In the dream it's disappointed in you.",
            "critical_failure": "Your sixteen-year-old self's handwriting haunts you. You feel very, very old.",
            "text_variants": [
                {
                    "conditions": {"flags": ["bucket_memoir"]},
                    "success": "You've already put your life in a book. The list can wait in the drawer with the typewriter ribbon. You're content.",
                    "critical_success": "You realise the book you wrote beats anything on that list. You tuck the list inside the front cover as a bookmark.",
                    "failure": "You dream about the list every night for a week. In the dream it has read your memoir and is disappointed in chapter four.",
                },
            ],
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Take the saucer round the moon once more",
            "description": "You've had the licence for years. One last lap.",
            "critical_failure": "You clip the moon and it's in all the papers.",
            "failure": "It won't start. You sit in it and make the noises.",
            "mild_failure": "You get half way and turn back for your glasses.",
            "mild_success": "A gentle lap, with a flask.",
            "success": "The whole Earth in the window. Nothing left to wish for.",
            "critical_success": "The aliens line the route and wave you round.",
            "conditions": {
                "experiences": ["saucer_pilot"],
            },
            "checks": {
                "intelligence": 1,
            },
            "sets": {
                "flags": ["bucket_moon"],
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
            },
            "failure_effects": {
                "health": -15,
            },
        },
    ],
}
