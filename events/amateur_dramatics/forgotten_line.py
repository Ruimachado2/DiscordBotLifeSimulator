# The Line Has Gone

EVENT = {
    "id": "play_forgotten_line",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Line Has Gone",
    "description": "You're centre stage. The other actor has finished. Everyone is looking at you, and where your line used to be there is only the sound of a kettle.",
    "options": [
        {
            "label": "Ad-lib",
            "description": "Say something, anything.",
            "critical_success": "What comes out is so much better than the script that it's printed in the next edition.",
            "success": "You bluff beautifully and nobody knows but the author.",
            "mild_success": "You say something about the weather and it gets you to the next cue.",
            "mild_failure": "You recite a bus timetable with feeling.",
            "failure": "You say 'Anyway' three times and leave.",
            "critical_failure": "You reveal the ending in act one. People go home.",
            "checks": {
                "intelligence": 1,
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_recorder_concert",
                                "option": "improvise_a_jazz_solo",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It's the recorder concert all over again, only it works first time and nobody knows but the author.",
                    "failure": "You make the noise that got you through the recorder concert. It doesn't translate.",
                }
            ],
        },
        {
            "label": "Stare meaningfully",
            "description": "Call it a dramatic pause.",
            "critical_success": "The pause lasts two minutes and is called the finest thing ever seen in the Scout hut.",
            "success": "The audience holds its breath. The line comes back.",
            "mild_success": "It works for a while, then someone coughs.",
            "mild_failure": "The prompter shouts the line so loudly the baby at the back wakes.",
            "failure": "Your eyes water and they think you've been taken ill.",
            "critical_failure": "Someone from first aid comes on stage with a blanket.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
            "difficulty": "hard",
        },
        {
            "label": "Ask for a prompt",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "play_gerry_needs_you",
                                "option": "run_his_lines_with_him",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Gerry owes you a page of lines, and hisses yours from the wings. On you go.",
                    "failure": "Gerry helps from the wings with 'You rang?', and you say it.",
                },
            ],
            "description": "There's no shame in it.",
            "critical_success": "You ask so charmingly that the audience shouts it for you, and joins in for the rest of the night.",
            "success": "The prompter delivers. On you go.",
            "mild_success": "She gives you the wrong line, but it's close.",
            "mild_failure": "The prompter has gone for a wee.",
            "failure": "She reads you the stage directions and you say them.",
            "critical_failure": "She reads you her shopping list and you deliver it as your dying words.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Recite one of your poems",
            "description": "It's in there somewhere, unlike the line.",
            "conditions": {
                "happened": [
                    {
                        "event": "rebel_storm_poetry",
                        "option": "read_it_at_the_open_mic",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "A small cloud forms, thunder lands exactly on the accusation, and they call it the best effect ever staged.",
            "success": "Your old poem fits the scene and it drizzles most dramatically.",
            "mild_success": "It gets you to the next cue, slightly damp.",
            "mild_failure": "It's the verse about your mum.",
            "failure": "The cloud opens over the prompter.",
            "critical_failure": "The hail brings down the French windows.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Look up to the lighting box",
            "description": "You did bring mints.",
            "critical_success": "The spotlight swings to the prompter's page, then bathes you in gold as you deliver it. Uproar.",
            "success": "The light picks out your line, chalked on the sofa. Saved.",
            "mild_success": "A helpful flicker. You get the gist.",
            "mild_failure": "It lights the fire exit. You consider it.",
            "failure": "The box is sucking a mint and isn't listening.",
            "critical_failure": "The spotlight goes out, and you're alone in the dark with the kettle.",
            "conditions": {
                "happened": [
                    {
                        "event": "play_mints_run_out",
                        "option": "bring_the_good_mints",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
