# The Gym (an activity: players pick it with /activity)

EVENT = {
    "id": "activity_gym",
    # An activity: never the day's event, its options are picked with /activity.
    "activity": True,
    "title": "The Gym",
    "description": "Time to get moving. Your trainers are by the door, looking hopeful.",
    "options": [
        {
            "label": "Pay for a gym session",
            "description": "Treadmills, weights and a mirror you try not to look at.",
            "critical_success": "You smash a personal best, the instructor high-fives you and someone asks for your routine. You float home on a cloud of endorphins.",
            "success": "A proper sweaty session. Your legs are jelly, your head is clear and you feel a little bit unstoppable.",
            "mild_success": "You do half your plan and spend the other half reading the safety notices. Still, it counts.",
            "mild_failure": "You spend most of the session working out how the rowing machine turns on. It doesn't. You row in silence, on nothing.",
            "failure": "You forget your trainers and train in your work shoes. Every step squeaks. Everyone hears. Nobody forgets.",
            "critical_failure": "You fall off the treadmill in front of the whole spin class. It's on someone's story by lunchtime, with music.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "failure": "You forget your trainers and train in your smartest shoes. Every step squeaks. Everyone hears. Nobody forgets.",
                }
            ],
            "conditions": {"flags": ["-item_gym"]},
            "checks": {"fitness": 1},
            "effects": {"money": "-S", "fitness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["gym_regular", "mood_pumped"]},
            "failure_sets": {"flags": ["gym_regular"]},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Train with your membership",
            "description": "Already paid for. No excuses left.",
            "critical_success": "You walk in like you own the place, and by the end of the session the regulars think you might. A new personal best on every machine.",
            "success": "You get your money's worth for once: a full session, a long shower and a smug walk home.",
            "mild_success": "A decent workout, cut short when someone takes your favourite bench and refuses to make eye contact.",
            "mild_failure": "You scan your card, change, look at the weights, and somehow end up in the café with a muffin.",
            "failure": "You pull on the wrong muscle trying to look casual near the squat rack. You leave walking like a crab.",
            "critical_failure": "Your membership card won't scan, the turnstile traps you and the whole reception watches a staff member free you with a spoon.",
            "conditions": {"flags": ["item_gym"]},
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["gym_regular", "mood_pumped"], "rep": {"gym_chads": "+1"}},
            "failure_sets": {"flags": ["gym_regular"]},
            "text_variants": [
                {
                    "conditions": {
                        "rep": {
                            "gym_chads": {
                                "min": 4,
                            },
                        },
                    },
                    "success": "Big Winston spots you through the whole session and weeps at your last set. A very good day.",
                    "mild_success": "Tiny Desmond gives you a hug mid-squat. It slows things down, pleasantly.",
                    "failure": "You pull something. The Chads aren't angry, only very, very sad.",
                },
            ],
        },
        {
            "label": "Go for a run",
            "description": "Free, fresh air, and only mildly humiliating.",
            "critical_success": "You run further than ever, a passing jogger nods at you with respect and a dog runs alongside for a mile. Pure joy.",
            "success": "A lovely run. Your lungs burn, the park is beautiful and you get home feeling brand new.",
            "mild_success": "You run to the end of the road and walk back, but you did run. Technically.",
            "mild_failure": "You get a stitch after four minutes and spend the rest of the run pretending to look at birds.",
            "failure": "It pours with rain the second you leave the house. You come home soaked, cold and somehow muddier than the dog.",
            "critical_failure": "A goose chases you round the whole park. You run your fastest time ever, but you'll never feel safe by the pond again.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "experiences": [
                            "ran_a_10k",
                        ],
                    },
                    "success": "An old 10K finisher never quite loses it. You glide round the park and get home feeling brand new.",
                    "mild_success": "You once ran ten whole kilometres. Today you manage two, with dignity.",
                    "failure": "You set off at your old 10K pace and are found on a bench, soaked, ten minutes later.",
                },
            ],
        },
    ],
}
