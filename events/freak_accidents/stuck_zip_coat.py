# The Stuck Zip

EVENT = {
    "id": "freak_stuck_zip_coat",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Stuck Zip",
    "description": (
        "It is freezing outside and you have put on your big winter coat. You zip it up to your chin, and the zip simply stops.\n\nIt will not go up, it will not go down, and you have a bus in four minutes. The coat has become a small padded prison."
    ),
    "options": [
        {
            "label": "Wiggle and tug gently",
            "description": "Calm, patient and fiddly.",
            "critical_success": "After a very gentle tug the zip glides free and you find a lost glove in the lining. You catch the bus with time to spare.",
            "success": "A caught thread comes loose and the zip runs smooth. You feel very clever with your hands.",
            "mild_success": "The zip frees itself after a minute of grumbling. You jog to the bus stop.",
            "mild_failure": "The zip moves an inch, then sticks again. You decide to wear it half-open and look stylish by accident.",
            "failure": "You wiggle so hard the pull-tab comes off in your hand. You wave at the bus as it leaves.",
            "critical_failure": "The zip comes away entirely, the coat falls open and the whole front has to be held together with a safety pin, a hair clip and hope.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-XS", "happiness": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ask a stranger for help",
            "description": "There is a man at the bus stop with kind eyes.",
            "critical_success": "The stranger is a retired tailor and fixes it in five seconds with a pencil. He tells you about his grandchildren and you both miss the bus happily.",
            "success": "A kind woman wiggles the zip in a way you could not and sets you free. You thank her warmly.",
            "mild_success": "A passer-by has a go and nearly does it. You manage the rest together.",
            "mild_failure": "The stranger tugs and the zip pinches your chin. You both apologise a lot.",
            "failure": "Three strangers join in and each has a different theory. Nothing improves and your chin is sore.",
            "critical_failure": "A small crowd forms, offers advice and takes a video. You are free eventually, with a story you would like to stop hearing.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "+XS", "happiness": "+XS"},
        },
        {
            "label": "Take it off over your head",
            "description": "Like a very large jumper.",
            "critical_success": "The coat slides off with a swoosh and you pop out into the cold feeling like a magician. A passing child claps.",
            "success": "A bit of wriggling and the coat comes off with only a minor hair disaster. You fix the zip with soap.",
            "mild_success": "It takes some effort and one elbow. You come out red-faced and with your hair full of static.",
            "mild_failure": "The coat sticks halfway over your head and you stand in the road in a coat tunnel, muttering.",
            "failure": "You are stuck with your arms up and your face in the lining. A cyclist rings his bell to show he feels sorry for you.",
            "critical_failure": "The coat will not come off or go back down. You end up shuffling to work as a padded flag, sleeves flapping.",
            "performance_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "The coat will not come off or go back down. You end up shuffling round the shops as a padded flag, sleeves flapping.",
                }
            ],
            "checks": {"fitness": 1},
            "effects": {"stress": "+S", "health": "-XS", "happiness": "-XS"},
        },
        {
            "label": "Go without a coat",
            "description": "Brave. Possibly foolish.",
            "critical_success": "The air is oddly mild and you stride about in your jumper, bold and lovely. Someone calls you a legend of the cold.",
            "success": "It is chilly but it wakes you up. By the time you arrive you have pink cheeks and feel rather proud.",
            "mild_success": "You shiver a bit but you survive and the bus is warm.",
            "mild_failure": "The wind is worse than you thought and your teeth chatter like a little drum.",
            "failure": "A sudden rain shower arrives and you stand at the stop soaked, noticing the dry coat in your bag.",
            "critical_failure": "It sleets, the bus is late and you arrive blue to the lips. You sneeze for a week.",
            "critical_failure_effects": {"health": -25},
            "checks": {"health": 1, "fitness": 1},
            "effects": {"happiness": "+S", "health": "-S", "stress": "+XS"},
        },
    ],
}
