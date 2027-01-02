# Ice Cream Van Chime Tester

EVENT = {
    "id": "job_chime_tester",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Ice Cream Van Chime Tester",
    "description": (
        "Mr Whippy's cousin has hired you to test new chimes for his ice cream van. "
        "You sit in the front seat with a clipboard while he plays one tune after another. "
        "So far he has tried Greensleeves, a polka and what sounds like a sad kettle.\n\n"
        "Children are gathering at the kerb to see what you think."
    ),
    "options": [
        {
            "label": "Pick the polka",
            "description": "It has a good beat.",
            "critical_success": "The polka draws a crowd that dances. Sales triple and the van's owner has to sit down for a minute.",
            "success": "The children love it and so do their parents. There is a queue to the end of the road.",
            "mild_success": "A few kids come running and the owner says 'good enough'.",
            "mild_failure": "The polka is cheerful but a bit fast, and one child follows the van for a mile.",
            "failure": "A dog starts howling along and the whole street joins in. It does not look good.",
            "critical_failure": "The polka gets stuck on repeat and plays for six hours straight. The neighbours form a small committee.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "standing": {"critical_failure": {"neighbours": "-2"}},
        },
        {
            "label": "Compose a new tune",
            "description": "You've always had a melody in you.",
            "critical_success": "Your jingle is so catchy that children hum it for weeks and the owner asks to buy it. He pays you in a very large cone.",
            "success": "The tune is lovely and simple. The owner asks you to write another.",
            "mild_success": "It sounds a bit like another tune, but nobody says which.",
            "mild_failure": "You can only remember four notes, so you play the four notes forever.",
            "failure": "The tune sounds like a smoke alarm. A child bursts into tears, though possibly out of respect.",
            "critical_failure": "The tune is accidentally broadcast across the whole estate at four in the morning. You are asked to leave.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "job_hold_music_composer",
                            },
                        ],
                    },
                    "success": "You use your best gas company hold music again. Children queue happily and wait for their call to be answered with an ice cream.",
                    "mild_success": "It's your hold music, sped up. People stand waiting, unsure why.",
                    "failure": "It's your hold music. Adults recognise it and become very upset about their gas bill.",
                },
            ],
        },
        {
            "label": "Test them on the children",
            "description": "They are the real judges.",
            "critical_success": "The children vote with great seriousness and pick a tune, and you earn a reputation as a fair man in sunglasses.",
            "success": "The kids give excellent notes and you present them to the owner like a delegation.",
            "mild_success": "The children quite like Greensleeves. One of them asks if it is a real song.",
            "mild_failure": "The children are more interested in your clipboard than the music.",
            "failure": "A child gives you a low score because 'the man is boring'. You are the man.",
            "critical_failure": "Parents arrive to ask why you are interviewing their children about ice cream. It takes ten minutes to explain.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_ice_cream_shortage",
                                "option": "hop_in_the_van_and_help",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The kids remember you from behind the counter and give excellent, honest notes.",
                    "failure": "A child says you gave her a small scoop in the heatwave. She gives you a low score.",
                },
            ],
        },
        {
            "label": "Buy yourself an ice cream",
            "key": "buy_yourself_a_99",
            "description": "Research. Obviously.",
            "critical_success": "The chocolate flake is the best you've ever had. The owner is moved, and gives you a second one 'for your notes'.",
            "success": "It is a very good ice cream and you give it five stars. The owner writes down 'five stars'.",
            "mild_success": "The ice cream is fine and your notes are mostly ice cream smudges.",
            "mild_failure": "It melts down your arm before you can eat it. You use your clipboard as a napkin.",
            "failure": "A seagull takes the flake and half the cone. You are given a replacement and a sympathetic nod.",
            "critical_failure": "You get brain freeze and drop the clipboard into the chimes. The van plays the sad kettle for a week.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "money": "-XS"},
        },
    ],
}
