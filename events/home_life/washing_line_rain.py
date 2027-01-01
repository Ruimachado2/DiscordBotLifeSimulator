# The Washing Line

EVENT = {
    "id": "home_washing_line_rain",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Washing Line",
    "description": (
        "The sky was blue when you pegged out a full load of washing. It is now the colour "
        "of a bruise, there's a rumble in the distance and a single fat raindrop has landed "
        "on your best shirt.\n\n"
        "You are at the other end of the house, holding a mug."
    ),
    "options": [
        {
            "label": "Sprint for the garden",
            "description": "Save what you can.",
            "critical_success": "You whip it all in before the first drop. The washing is dry, you are dry and for one glorious moment you are king of the garden.",
            "success": "You grab the lot in two armfuls. A bit damp, but saved. You feel like a hero in slippers.",
            "mild_success": "You save most of it. One sock is lost to the wind and waves at you as it goes.",
            "mild_failure": "You save half, soak the other half and are yourself rather wet. The mug survives.",
            "failure": "You slip on the wet patio and take the line down with you. The whole load lands in the flower bed.",
            "critical_failure": "The line snaps and wraps round your legs. You are discovered by the neighbour, tied up in your own pants, in the rain.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": "-XS", "stress": "+M"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Let it rain",
            "description": "Free rinse cycle.",
            "critical_success": "The rain washes everything so well, and the sun comes straight back to dry it. The washing smells like fresh air for a week.",
            "success": "It's a short shower. By teatime everything is clean and the sun has returned like nothing happened.",
            "mild_success": "It's a heavy shower. You hang everything over radiators and the flat smells like a wet dog.",
            "mild_failure": "It rains all afternoon. You bring in a basket of cold wet cloth and a growing sense of defeat.",
            "failure": "It rains for three days. The washing starts to smell, and then to look at you.",
            "critical_failure": "The rain comes with a gust and sends your favourite shirt into next door's pond. You see it float, majestic, then sink.",
            "checks": {"happiness": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Ask the neighbour for help",
            "description": "Shout across the fence.",
            "critical_success": "The neighbour and her three teenagers swoop in like a rescue crew. You are all friends by the time the last sock is in.",
            "success": "The neighbour hops the fence and helps you grab the lot. You owe her a cup of tea and a long chat.",
            "mild_success": "She helps with half of it, then goes in because her own washing is out. Fair.",
            "mild_failure": "She hears you but misunderstands and passes you a ladder. It's very kind and not at all useful.",
            "failure": "She's out, her teenager answers and helpfully films the whole thing from a window.",
            "critical_failure": "She helps, but accidentally takes the wrong pants and you spend the next week not looking at each other.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "standing": {"success": {"neighbours": "+1"}, "critical_success": {"neighbours": "+2"}},
            "text_variants": [
                {
                    "conditions": {"cast": {"neighbour": {"min": 2}}},
                    "success": "{neighbour} is over the fence before the second drop. You owe them a cup of tea and a long chat, and you don't mind.",
                },
                {
                    "conditions": {"cast": {"neighbour": {"max": -2}}},
                    "failure": "{neighbour} opens an upstairs window, says 'shame', and closes it again.",
                },
            ],
        },
        {
            "label": "Run a quick dry in the tumble dryer",
            "description": "Pretend you meant to.",
            "critical_success": "The tumble dryer makes everything fluffy and warm, the smell fills the house and you feel absurdly cosy and rich.",
            "success": "Everything is dry in an hour. The electric bill will be noted but not yet looked at.",
            "mild_success": "Most of it works. A few things come out the size of a doll's clothes, but you can give them away.",
            "mild_failure": "The dryer is already full of last week's laundry. You wrestle with a mountain of socks.",
            "failure": "A favourite jumper shrinks to the size of a hand puppet. You put it on your hand and look sadly at it.",
            "critical_failure": "The dryer gives up with a sad little sigh, then catches fire and takes the clean washing and the worktop with it.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": -170},
        },
    ],
}
