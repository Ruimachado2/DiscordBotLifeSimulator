# The Lecture Capture

EVENT = {
    "id": "college_lecture_capture",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Lecture Capture",
    "description": (
        "The university has just emailed a link to the lecture recordings. "
        "The microphone, you realise, has been clipped to your seat all "
        "term.\n\n"
        "Fourteen weeks of your sighs, your snacks and the quiet "
        "conversations you had with your pen are now available online, in "
        "high quality, to anyone with a student login."
    ),
    "options": [
        {
            "label": "Own it",
            "description": "Share the best bits with a caption.",
            "critical_success": "Your sighing is hailed as 'quietly heroic'. The clip of you whispering to your pen gets a hundred thousand views and a small fan club.",
            "success": "You post the funniest clips yourself. People love it and call it 'relatable', and your pen gets a mention.",
            "mild_success": "A few people laugh and send you a thumbs up. You'll take it.",
            "mild_failure": "The clip you chose is the one of you sneezing into a crisp packet. It has no replies.",
            "failure": "The clip you chose reveals that you've been asleep since week three. The comments are not kind.",
            "critical_failure": "The clip you chose reveals your honest opinion of the lecturer, who is watching. He leaves a long and carefully worded reply.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "critical_success_sets": {"flags": ["mood_viral"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "college_lecture_hall_pigeon"}],
                        "not_happened": [
                            {
                                "event": "college_lecture_hall_pigeon",
                                "option": "try_to_usher_it_out",
                            },
                            {
                                "event": "college_lecture_hall_pigeon",
                                "option": "sneak_out_and_leave_them_to_it",
                            },
                        ],
                    },
                    "success": "Your best clip is you whispering to a pigeon about tariffs. It is the most watched lecture the university has ever had.",
                    "failure": "The pigeon comes across far better than you. The comments want it to have your place.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_secret_handshake",
                                "option": "teach_it_to_the_whole_year",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You post the best clips yourself, ending on the handshake. People love it.",
                },
            ],
        },
        {
            "label": "Ask for the recordings to be deleted",
            "description": "Fill in the form. There's a form.",
            "critical_success": "The form is approved instantly and the IT department, moved by your honesty, deletes it all and sends you a nice biscuit.",
            "success": "After three emails and a signed declaration, the recordings are quietly removed.",
            "mild_success": "Some of the recordings are removed. The ones with the pen are not.",
            "mild_failure": "The form needs a second form. The second form needs a witness. You are on the third week.",
            "failure": "The form is lost and the IT department politely says nobody has ever deleted anything. Anywhere.",
            "critical_failure": "The email goes to the entire university mailing list, with the clips attached. You have, accidentally, made it worse.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Watch them all",
            "description": "Because you might as well revise.",
            "critical_success": "You discover you actually learned everything, subconsciously, and ace the next paper. You also catch a lecturer's joke that was good.",
            "success": "Watching the lectures back is a great way to revise. You notice what you missed, and what you ate.",
            "mild_success": "You get through nine lectures at double speed. Everything is squeaky and slightly funnier.",
            "mild_failure": "Fourteen weeks is a lot. You fall asleep in week four, for the second time.",
            "failure": "You hear yourself eating for six hours straight and lose your appetite and the plot.",
            "critical_failure": "You watch yourself and realise you've been saying 'to be fair' every eleven seconds. You can't stop hearing it.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "stress": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Ignore it completely",
            "description": "Nobody watches those anyway.",
            "critical_success": "Nobody watches. At all. You are mildly insulted, but wholly free.",
            "success": "You ignore it, and nothing happens. Nobody mentions it. It's perfect.",
            "mild_success": "Only two people watch it, and both are in your seminar group. They are very kind.",
            "mild_failure": "Someone quotes you in the canteen. You pretend not to hear.",
            "failure": "A friend plays your whispering at a house party. Everybody joins in, word for word.",
            "critical_failure": "The recordings are used in the department's open day as an example of 'authentic student life'. Your voice is on the leaflet.",
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
