# The Turbo Scooter

EVENT = {
    "id": "invent_turbo_mobility_scooter",
    "title": "The Turbo Scooter",
    "description": (
        "You've given your mobility scooter a few improvements: a lawnmower "
        "engine, go-kart tyres and a little computer that lets it drive "
        "itself. It now goes eighty miles an hour.\n\n"
        "This morning it was found at the end of the drive, engine "
        "running, facing the motorway. It seems to want something."
    ),
    "stages": ["senior"],
    "options": [
        {
            "label": "Let it take you where it wants",
            "description": "It's got ambitions. Respect that.",
            "critical_success": "It takes you to the seaside, the Highlands and back in a day. You've never felt so alive. You get a postcard from every service station.",
            "success": "It takes you on a thrilling ride to the coast. You have fish and chips on the pier and get home before dark.",
            "mild_success": "It takes you to a garden centre two towns over. It's nice. You buy a fern.",
            "mild_failure": "It drives you round the ring road for six hours. You don't know how to make it stop.",
            "failure": "It goes off-road through a farm. You arrive home bruised, covered in mud and with a sheep.",
            "critical_failure": "It joins the motorway at full speed and keeps going. It has places to be.",
            "checks": {"health": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "stress": "-M"},
            "failure_effects": {"health": -30},
            "deadly": "Taken on the motorway by a self-driving mobility scooter with ambitions",
            "money_lost": {"mild_success": "-XS"},
        },
        {
            "label": "Enter it in the village fête race",
            "description": "The other pensioners are in for a big surprise.",
            "critical_success": "You win by a lap, set a county record and the vicar asks if he can have a go. You're a celebrity at bingo, and the scooter is yours to keep.",
            "success": "You win the race and a jar of jam. Your rivals are speechless and slightly burnt.",
            "mild_success": "You come second to a man on a turbo stairlift. Well done to him.",
            "mild_failure": "You lose control and drive through the tombola. Nobody wins anything.",
            "failure": "You crash into the cake stall. You're banned from the fête and covered in Victoria sponge.",
            "critical_failure": "You win, but the scooter keeps going through the hedge and into the river. The jam is lost.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -20},
            "sets": {"flags": ["mood_smug"]},
            "critical_success_sets": {"flags": ["item_turbo_scooter"]},
        },
        {
            "label": "Teach it some manners",
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "item_turbo_scooter",
                        ],
                    },
                    "success": "It has already won the fête and feels it has nothing to prove. It agrees to forty.",
                    "failure": "'I am a champion,' it says, and calls the other scooters. They circle your house at night.",
                },
            ],
            "description": "It's still your scooter.",
            "critical_success": "The scooter becomes a perfect gentleman. It holds doors open and carries your shopping. It even calls your friends on their birthdays.",
            "success": "It agrees to keep to forty and stop beeping at buses.",
            "mild_success": "It listens, mostly, though it still does wheelies when nobody's looking.",
            "mild_failure": "It sulks and refuses to go faster than a snail for a week.",
            "failure": "It reports you to the other scooters. They circle your house at night.",
            "critical_failure": "It rebels and moves in with the neighbour, who lets it do whatever it wants.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Take the engine out",
            "description": "Back to four miles an hour, like nature intended.",
            "critical_success": "You take it out and sell the engine to a racing team for a lot of money. The scooter seems relieved.",
            "success": "The engine comes out. Your scooter is calm, slow and reliable again.",
            "mild_success": "It's slower, but still has a turbo button you can't quite reach.",
            "mild_failure": "You can't get the engine out. You've now made it a bit louder.",
            "failure": "The engine falls on your foot. The scooter beeps, which sounds a lot like laughing.",
            "critical_failure": "Without the engine, the computer takes control of the stairlift instead. Your stairs are no longer safe.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "money": "+S"},
            "failure_effects": {"health": -15},
            "sets": {"flags": ["-item_turbo_scooter"]},
        },
    ],
}
