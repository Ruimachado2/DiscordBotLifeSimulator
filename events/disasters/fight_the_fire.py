# Dealing with a spreading fire (data/disasters.py).

EVENT = {
    "id": "disaster_fight_the_fire",
    "title": "The Fire Is Spreading",
    "description": (
        "The fire hasn't gone out. If anything, it's made itself comfortable. It's eaten the tea towels and it's looking hungrily at the sofa. Your smoke alarm has given up and is just quietly sobbing.\n\nEvery night you leave it, it'll get further."
    ),
    "conditions": {"flags": ["disaster_fire"]},
    "no_tokens": True,
    "options": [
        {
            "label": "Call the fire brigade",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "disaster_start_chip_pan",
                                "option": "order_a_takeaway_and_close_the_kitchen_door",
                                "outcome": "loss",
                            },
                        ],
                    },
                    "success": "The fire brigade puts it out, and asks about the takeaway menu on the door. The fire is out.",
                    "failure": "They put out the wrong house, then stay for your leftover curry. Yours keeps burning.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_thermostat_war",
                            },
                        ],
                    },
                    "success": "The fire brigade puts it out, and somebody in your house still says it was only nice and warm. The fire is out.",
                },
            ],
            "description": "It's what they're for. It'll cost you in callout fees and embarrassment.",
            "critical_success": "The fire brigade arrives in four minutes, puts it out in five and stays for tea. One of them is quite handsome. The fire is out.",
            "success": "The fire brigade puts it out and gives you a leaflet about chip pans. The fire is out.",
            "mild_success": "They put it out, after a lot of hosing. Everything's wet, but the fire is out.",
            "mild_failure": "The fire engine gets stuck behind a bin lorry. By the time it arrives, the fire has moved on.",
            "failure": "They put out the wrong house. Yours keeps burning.",
            "critical_failure": "The fire brigade arrives, and their hose has a hole in it. The fire spreads while they argue about it.",
            "checks": {"social": 1},
            "effects": {"money": "-M", "stress": "-L"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-disaster_fire"], "rep": {"council": "+1"}},
            "failure_sets": {"flags": ["spread_fire"]},
        },
        {
            "label": "Fight it yourself with the garden hose",
            "description": "Brave. Possibly stupid.",
            "critical_success": "You put it out single-handed, like a hero in a film. The neighbours cheer. The fire is out.",
            "success": "After a long, smoky battle, you win. The fire is out. You smell like a bonfire for a week.",
            "mild_success": "You get it out, losing your eyebrows in the process. The fire is out.",
            "mild_failure": "The hose isn't long enough. The fire spreads while you look for an extension.",
            "failure": "The hose pops off the tap. You stand there squirting nothing as it spreads.",
            "critical_failure": "You get far too close. The fire spreads, and you need a long lie-down in hospital.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"health": -25},
            "standing": {"critical_success": {"neighbours": "+1"}},
            "sets": {"flags": ["-disaster_fire"]},
            "failure_sets": {"flags": ["spread_fire"]},
            "deadly": "Fought a house fire with a garden hose",
        },
        {
            "label": "Let it burn out on its own",
            "description": "Everything burns out eventually.",
            "critical_success": "It runs out of things it likes and goes out by itself. A lucky escape.",
            "success": "The fire gets bored of the damp walls and dies down. It's out, for now.",
            "mild_success": "It smoulders out overnight. It's out, just about.",
            "mild_failure": "It does not burn out. It burns on.",
            "failure": "It finds the gas meter. It does not burn out.",
            "critical_failure": "It finds the fireworks you were saving for bonfire night.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
            "sets": {"flags": ["-disaster_fire"]},
            "failure_sets": {"flags": ["spread_fire"]},
        },
        {
            "label": "Ring the Gym Chads",
            "description": "A bucket chain with biceps.",
            "critical_failure": "Big Winston hugs you so hard you can't point to the fire. It spreads while you're being comforted.",
            "failure": "They throw the bucket but not the water, very far, repeatedly. It spreads.",
            "mild_failure": "Tiny Desmond treats every bucket as a gym exercise and stops at twelve to rest.",
            "mild_success": "A long chain of enormous people passes a single washing-up bowl. It works.",
            "success": "Bernadette blows on it. The fire is out. Big Winston weeps with pride.",
            "critical_success": "They put it out, repaint the room and leave you a protein shake and a kind card.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "flags": [
                    "item_gym",
                ],
            },
            "sets": {
                "flags": [
                    "-disaster_fire",
                ],
                "rep": {
                    "gym_chads": "+1",
                },
            },
            "failure_sets": {
                "flags": [
                    "spread_fire",
                ],
            },
        },
        {
            "label": "Run a one-person bucket chain",
            "description": "Fill, pass, throw. You have the hands for it.",
            "critical_failure": "Your hands pass the bucket to each other so fast that nobody remembers to fill it. The fire spreads.",
            "failure": "The third hand throws the bucket at the other two. The fire spreads.",
            "mild_failure": "You can't agree with yourself about the rhythm. The fire spreads while you sort it out.",
            "mild_success": "Fill, pass, throw, repeat. It takes all night, but the fire is out.",
            "success": "You are a whole fire brigade in one cardigan. The fire is out.",
            "critical_success": "The neighbours gather to watch the finest bucket chain ever performed by one person. The fire is out, and they clap.",
            "conditions": {
                "flags": ["mut_third_arm"],
            },
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "standing": {"critical_success": {"neighbours": "+1"}},
            "sets": {
                "flags": ["-disaster_fire"],
            },
            "failure_sets": {
                "flags": ["spread_fire"],
            },
        },
        {
            "label": "Send {hench} in for the photo albums",
            "description": "It's in the job description. Somewhere near the bottom.",
            "critical_failure": "{hench} comes out with a toaster manual and no eyebrows. The albums are still in there, and the fire spreads.",
            "failure": "{hench} goes in, makes a sandwich out of habit and comes out again. The fire spreads.",
            "mild_failure": "{hench} saves a photo frame with the shop's picture still in it. The fire spreads.",
            "mild_success": "{hench} saves the albums and beats the flames out with the biggest one. The fire is out.",
            "success": "{hench} walks out calmly with the albums under one arm, having put the fire out on the way. 'No problem,' they say.",
            "critical_success": "{hench} saves the albums, puts out the fire and does the dusting. You may never deserve them.",
            "conditions": {
                "flags": ["has_henchperson"],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": ["-disaster_fire", "hench_loyalty_up"],
            },
            "failure_sets": {
                "flags": ["spread_fire", "hench_loyalty_down"],
            },
        },
        {
            "label": "Let Crumbles raise the alarm",
            "description": "Nobody knows burning like a toaster.",
            "critical_failure": "Crumbles gets excited and joins in.",
            "failure": "It shouts 'DONE!' over and over. Nobody comes. The fire spreads.",
            "mild_failure": "It's so busy judging the fire's technique that it forgets to call anyone.",
            "mild_success": "It dings until the neighbours come with buckets. The fire is out.",
            "success": "It dings before you've smelt a thing, and talks you through it. The fire is out.",
            "critical_success": "It dings in a pattern every appliance on the street understands. The washing machines arrive. The fire is out.",
            "conditions": {
                "flags": ["pet_toaster"],
            },
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["-disaster_fire"],
            },
            "failure_sets": {
                "flags": ["spread_fire"],
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
