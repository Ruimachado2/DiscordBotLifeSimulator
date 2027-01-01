# The Resolution

EVENT = {
    "id": "season_winter_gym_resolution",
    "season": "winter",
    "weight": 2,
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Resolution",
    "description": (
        "It's the dark, frosty end of winter and your New Year's "
        "resolution is still technically alive, wheezing in a corner. "
        "You promised yourself you'd get fit this year.\n\n"
        "The gym is full of people in brand-new January leggings, all "
        "staring at the one working treadmill."
    ),
    "options": [
        {
            "label": "Go all in",
            "description": "Every machine. Every class. Today.",
            "text_variants": [
                {
                    "conditions": {"flags": ["gym_regular"]},
                    "success": "You're a regular, so the January crowd parts for you. You show a stranger how the treadmill works and leave glowing.",
                    "critical_success": "The newcomers think you work there. You run an accidental class and get a round of sweaty applause.",
                    "failure": "You're a regular, so you show off in front of the January lot. The machine launches you gently onto the floor.",
                },
            ],
            "difficulty": "hard",
            "critical_success": "You smash every class, befriend the terrifying spin instructor and discover you actually love it. The resolution survives winter, and so do you.",
            "success": "You sweat through a full session and walk out glowing. Something deep inside you has decided it likes moving.",
            "mild_success": "You manage the warm-up and half a class, then lie on a mat 'stretching' for forty minutes. Still, it's a start, and you'll be back.",
            "mild_failure": "You do one squat, see yourself in the mirror and quietly go to the vending machine instead.",
            "failure": "You try a machine you don't understand and it launches you gently onto the floor. Your pride and your hamstring both hurt.",
            "critical_failure_effects": {"health": -30},
            "critical_failure": "You fall off the treadmill, take out a stack of yoga balls and bounce, rather beautifully, into the pool. The gym bans you 'for the season'.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"health": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "sets": {"personality": {"active": "+1"}},
        },
        {
            "label": "Cold-water swimming",
            "description": "Everyone online says it changed their life.",
            "critical_success": "You walk into the freezing lake, scream once and feel every cell in your body wake up and applaud. The other swimmers adopt you. You've never felt more alive.",
            "success": "The water is brutal and then, suddenly, wonderful. You leave tingling, proud and a little bit smug.",
            "mild_success": "You get in up to your knees and declare it a full swim. Your knees feel fantastic.",
            "mild_failure": "You get in, get out and spend the afternoon unable to feel your toes. Your teeth chatter in Morse code.",
            "failure": "A duck chases you out of the lake. You run home damp, shivering and sneezing.",
            "critical_failure_effects": {"health": -25},
            "critical_failure": "You jump in, freeze solid in a heroic pose and have to be thawed by a lifeguard with a hairdryer. Someone sells the photo as a postcard.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"health": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_brisk_dip",
                                "option": "charge_straight_in",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After Little Bracing, a lake holds no terrors. You leave tingling and very smug.",
                }
            ],
        },
        {
            "label": "Walk to the shops instead",
            "description": "It counts. It absolutely counts.",
            "difficulty": "easy",
            "critical_success": "Your little walk turns into a frosty adventure through the park, with a robin, a sunrise and a free sausage roll. Best exercise ever.",
            "success": "A crisp winter walk, a bit of sunshine and a pastry as a reward. Balance.",
            "mild_success": "You walk there, but the pastry on the way back undoes most of it. Still, the fresh air was nice.",
            "mild_failure": "You slip on the ice outside the shop and do an unwilling split. The cashier gives you a sympathetic biscuit.",
            "failure": "It sleets the whole way. You arrive home soaked and the shop was shut.",
            "critical_failure": "You slide down the icy hill on your back like a penguin, straight into a bin. The bin wins.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "happiness": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Let the resolution go",
            "description": "It had a good run. Three weeks is a good run.",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_gym"]},
                    "success": "You keep the membership, let go of the guilt and feel a wonderful weight lift. Not literally. But wonderfully.",
                    "mild_failure": "You try to cancel the membership and are passed between six departments. They charge you for the call, and you're still a member.",
                },
            ],
            "critical_success": "You hold a tiny, dignified funeral for the resolution, eat cake in its honour and feel completely free. The relief is better than abs.",
            "success": "You recycle the gym leaflet and feel a wonderful weight lift. Not literally. But wonderfully.",
            "mild_success": "You give up, mostly, but keep the gym bag by the door to feel slightly better about yourself.",
            "mild_failure": "You ring the gym to say you won't be joining and are passed between six departments. There's a fee for not joining, payable now.",
            "failure": "Every advert you see is now a gym advert. The resolution haunts you, doing sit-ups.",
            "critical_failure": "You go to tell the gym in person. The office for giving up is up four flights of stairs. You arrive gasping, and they're closed.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "money_lost": {"mild_failure": "-S"},
        },
    ],
}
