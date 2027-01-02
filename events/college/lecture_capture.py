# The Lecture Capture

EVENT = {
    "id": "college_lecture_capture",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "Your Lectures Were Recorded",
    "description": (
        "The university has just emailed a link to the lecture recordings. The microphone, you realise, has been attached to your seat all term.\n\nFourteen weeks of your sighs, your snacks and the quiet conversations you had with your pen are now online, very clear, for any student to hear."
    ),
    "options": [
        {
            "label": "Be proud of it",
            "key": "own_it",
            "description": "Share the best bits with a caption.",
            "critical_success": "People call your sighing 'quietly heroic'. A hundred thousand people watch the part where you whisper to your pen, and you get a small fan club.",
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
            "description": "There is a form to fill in.",
            "critical_success": "The form is approved at once and the computer team, touched by your honesty, deletes it all and sends you a nice biscuit.",
            "success": "After three emails and a signed declaration, the recordings are quietly removed.",
            "mild_success": "Some of the recordings are removed. The ones with the pen are not.",
            "mild_failure": "The form needs a second form. The second form needs a witness. You are on the third week.",
            "failure": "The form is lost and the computer team politely says nobody has ever deleted anything. Anywhere.",
            "critical_failure": "The email goes to the entire university mailing list, with the clips attached. You have, accidentally, made it worse.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Watch them all",
            "description": "Because you might as well revise.",
            "critical_success": "You find you actually learned everything without knowing it, and get top marks in the next exam. You also hear a lecturer make a good joke.",
            "success": "Watching the lectures back is a great way to revise. You notice what you missed, and what you ate.",
            "mild_success": "You get through nine lectures at double speed. Everything is squeaky and slightly funnier.",
            "mild_failure": "Fourteen weeks is a lot. You fall asleep in week four, for the second time.",
            "failure": "You hear yourself eating for six hours, lose your appetite and forget what the lecture was about.",
            "critical_failure": "You watch yourself and realise you've been saying 'to be fair' every eleven seconds. You can't stop hearing it.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "stress": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Ignore it completely",
            "description": "Nobody watches those anyway.",
            "critical_success": "Nobody watches. At all. You are a little insulted, but completely free.",
            "success": "You ignore it, and nothing happens. Nobody mentions it. It's perfect.",
            "mild_success": "Only two people watch it, and both are in your seminar group. They are very kind.",
            "mild_failure": "Someone quotes you in the canteen. You pretend not to hear.",
            "failure": "A friend plays your whispering at a house party. Everybody joins in, word for word.",
            "critical_failure": "The university shows the recordings to visitors as an example of 'real student life'. Your voice is on the leaflet.",
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
