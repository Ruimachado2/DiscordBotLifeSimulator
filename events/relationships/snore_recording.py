# The Snore Recording

EVENT = {
    "id": "rel_snore_recording",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Snore Recording",
    "description": (
        "{partner} has been told, by a trusted source, that they snore. "
        "They deny it with great dignity. You, who have been awake since "
        "two, have set your phone to record them overnight.\n\n"
        "It is now morning. The file is called 'night.mp3' and it is "
        "forty minutes long. {partner} is standing at the door, waiting."
    ),
    "options": [
        {
            "label": "Play it back, gently",
            "description": "Evidence, but with love.",
            "critical_success": "{partner} listens, laughs and gives the snore a stage name. Then they book a doctor's appointment, and you sleep much better.",
            "success": "{partner} is amazed. They admit it, laugh and agree to try a nasal strip. You are happy.",
            "mild_success": "{partner} accepts it, but says the recording 'makes me sound old'. They buy earplugs for you out of kindness.",
            "mild_failure": "{partner} says the recording is 'obviously your own breathing'. You both go quiet and then sulk.",
            "failure": "{partner} asks you to turn it off after thirty seconds, deeply wounded, and doesn't speak at breakfast.",
            "critical_failure": "The recording also captures you talking in your sleep, and it is worse. {partner} plays it at dinner with friends.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "rel_sleepwalking_partner"}],
                        "not_happened": [
                            {
                                "event": "rel_sleepwalking_partner",
                                "option": "take_them_to_a_sleep_clinic",
                                "outcome": "win",
                            }
                        ],
                    },
                    "success": "Halfway through, the recording switches from snoring to {partner} explaining their plans for the extension. You both listen, amazed, and agree to a nasal strip.",
                    "failure": "{partner} hears their own sleeping voice ordering twelve tonnes of gravel and doesn't speak to you for the morning.",
                }
            ],
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-S", "social": "+S"},
        },
        {
            "label": "Make it into a song",
            "description": "Add a beat. Everything is better with a beat.",
            "critical_success": "Your snore remix is a masterpiece. {partner} sends it to the family and it becomes the anthem of the house. You are both proud.",
            "success": "The remix is funny and catchy. {partner} claims creative ownership and you let them have it.",
            "mild_success": "The song is only so-so. {partner} hums it all week, and it's a bit annoying.",
            "mild_failure": "The beat is wrong. {partner} says it sounds like a washing machine in a cave.",
            "failure": "{partner} finds it insulting, and goes to the sofa. The sofa is quieter than you are.",
            "critical_failure": "The remix is accidentally sent to your boss. They reply with a single thumbs up and a very worrying question mark.",
            "performance_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "The remix is accidentally sent to your nan. She replies with a single thumbs up and a very worrying question mark.",
                }
            ],
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
        },
        {
            "label": "Say nothing and buy earplugs",
            "description": "Peace by retreat.",
            "critical_success": "The earplugs are fantastic. You sleep like a baby, {partner} snores like a baby, and no one ever speaks of it.",
            "success": "The earplugs work wonderfully. You sleep better and feel kind about it.",
            "mild_success": "The earplugs help, a bit. You still hear a low rumble like a distant lorry.",
            "mild_failure": "The earplugs are too small. One gets lost in the bed and found a week later.",
            "failure": "The earplugs work so well you sleep through your alarm. You are late for everything.",
            "critical_failure": "The earplugs work so well you miss {partner} calling you in the night. You are hurt to find out later they were only asking for water.",
            "checks": {"health": 1},
            "effects": {"money": "-XS", "health": "+S", "stress": "-S"},
        },
        {
            "label": "Take turns sleeping in the spare room",
            "description": "A civilised rota.",
            "critical_success": "The rota is so well-managed you both feel like new people. You look forward to every sleepover in the spare room like a mini-break.",
            "success": "A fair rota, with a small sign-up sheet. Both of you get more sleep and see more of each other awake.",
            "mild_success": "It works on weekdays. On weekends, you both end up in the same bed anyway.",
            "mild_failure": "{partner} claims the spare room is theirs. You don't get a say.",
            "failure": "You both want the spare room on the same night. There is a short and dignified fight over a pillow.",
            "critical_failure": "The spare room is full of boxes, so you both sleep on the floor. You wake up bruised and wiser.",
            "checks": {"social": 1, "health": 1},
            "effects": {"health": "+S", "happiness": "+XS", "social": "-XS"},
        },
    ],
}
