# The Screen-Time Lockbox

EVENT = {
    "id": "adolescence_screen_time_lockbox",
    "stages": ["teen"],
    "conditions": {"living": "parents"},
    "title": "The Screen-Time Lockbox",
    "description": (
        "Your parents have bought a small plastic box with a timer and a lid. At "
        "nine o'clock every night, your phone goes inside, and the box won't open "
        "until morning.\n\n"
        "It has a little green light that blinks at you. You are convinced it is "
        "smug about this."
    ),
    "options": [
        {
            "label": "Hand it over with dignity",
            "description": "Read a book, like it's 1996.",
            "critical_success": "You sleep like a log, wake up refreshed and find a book you actually love. Your parents write it on the calendar.",
            "success": "A quiet evening, a good sleep and a rather smug morning.",
            "mild_success": "You get through it with only a little sighing.",
            "mild_failure": "You lie awake listening to the box blink.",
            "failure": "You read a whole chapter and remember nothing at all.",
            "critical_failure": "The book is your little brother's diary. You read three pages before you realise.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"stress": "-S", "intelligence": "+S", "academics": "+S"},
            "failure_effects": {"stress": "+S", "academics": "-XS"},
        },
        {
            "label": "Try to pick the lock",
            "description": "It's only plastic. How hard can it be?",
            "critical_success": "It pops open with a click. You check one message, shut it again and feel like a spy.",
            "success": "You get it open with a hairgrip and a lot of courage.",
            "mild_success": "You get the lid up an inch, enough to read a notification.",
            "mild_failure": "You jam it. It beeps. You wait to see if anyone heard.",
            "failure": "The box starts a loud countdown that can be heard from the landing.",
            "critical_failure": "It locks you out for a whole weekend, and your parents set it to 'cautious'.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Negotiate an extra half hour",
            "description": "Prepare a presentation with charts.",
            "critical_success": "Your charts are so good they give you an hour, and ask you to do the household budget.",
            "success": "You get thirty extra minutes, on a trial basis.",
            "mild_success": "You get fifteen extra minutes and a strong sense of being watched.",
            "mild_failure": "They agree, but only on Sundays, and only in the kitchen.",
            "failure": "They fold up your charts and add ten minutes to your bedtime.",
            "critical_failure": "They use your own charts as evidence against you, in front of your grandmother.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_curfew_presentation",
                                "option": "present_with_total_confidence",
                            }
                        ]
                    },
                    "success": "You bring back the pie charts from the curfew talk, relabelled. You get thirty extra minutes, on a trial basis.",
                    "mild_success": "They recognise the pie charts. You get ten minutes, for effort.",
                    "failure": "'Not the pie charts again,' says your dad. They fold them up and add ten minutes to your bedtime.",
                }
            ],
        },
        {
            "label": "Hide a second phone in a sock",
            "description": "An old one. It still has one bar of battery.",
            "critical_success": "The old phone has a forgotten game on it. You reach level 90 in a single night.",
            "success": "You check three messages and put it back unnoticed. A small victory.",
            "mild_success": "The battery dies at the best bit, but you got most of the film.",
            "mild_failure": "Your sock is on the wrong foot in the morning, and your mum looks at it a long time.",
            "failure": "The phone rings. It's a nuisance call about your car's warranty. You haven't got a car.",
            "critical_failure": "Your parents find it, and give you a lecture about socks.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+M", "social": "-XS"},
        },
    ],
}
