# The Book Day Costume

EVENT = {
    "id": "school_book_day_costume",
    "stages": ["teen"],
    "title": "The Book Day Costume",
    "description": (
        "It is World Book Day and you forgot. Everybody else is a wizard, a "
        "detective or a very convincing caterpillar. You are in a normal "
        "uniform, holding a normal bag.\n\n"
        "The form tutor has just announced a prize for 'most creative effort'."
    ),
    "options": [
        {
            "label": "Go as a character from the bag",
            "description": "Improvise with what you've got.",
            "critical_success": "You turn your PE kit, a ruler and a lunchbox into a perfect hero. You win the prize and a bookmark.",
            "success": "A ruler becomes a sword and a jumper a cloak. Everyone claps.",
            "mild_success": "You are a 'tired student', which is a real book if you don't check too carefully.",
            "mild_failure": "Nobody guesses who you are. Even you aren't sure.",
            "failure": "You say you're a hero from a book that doesn't exist, and have to write the plot.",
            "critical_failure": "Your costume falls apart in assembly, and you are a heap of stationery.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Say you're a 'man of mystery'",
            "description": "Wear the uniform and look as if you know a secret.",
            "critical_success": "You say nothing all day, and by lunchtime the school writes a mystery about you.",
            "success": "People believe it. You get a lot of respectful nods.",
            "mild_success": "A couple of teachers accept it. Most people think it's a bit lazy.",
            "mild_failure": "Someone says 'you're just in uniform' and the mystery dies.",
            "failure": "Your form tutor says it doesn't count and you have to do a poster instead.",
            "critical_failure": "The mystery is solved by the end of period one, and the solution is 'forgot'.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "+XS"},
        },
        {
            "label": "Borrow something from the library",
            "description": "Book Day, after all.",
            "critical_success": "The librarian finds you a full outfit from an old production. You look magnificent.",
            "success": "You borrow a hat and a cloak, and nobody notices anything wrong.",
            "mild_success": "You borrow a cloak that's a bit short. Your ankles are cold.",
            "mild_failure": "The librarian whispers a long lecture on returning things. You listen to all of it.",
            "failure": "The costume is for a much smaller person. You look like a sofa in a hat.",
            "critical_failure": "You come out wearing a stuffed owl. It isn't yours. You are asked about it.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "play_costume_cupboard",
                                "option": "sew_your_own",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You don't need the library. A bit of old curtain and you're a wizard in ten minutes.",
                }
            ],
        },
        {
            "label": "Pretend to be ill",
            "conduct": "shifty",
            "description": "Go to the medical room.",
            "critical_success": "The nurse gives you biscuits and a blanket and says you can go home. You spend the afternoon reading.",
            "success": "You spend a pleasant hour on a cold bed and avoid the whole thing.",
            "mild_success": "You are sent back after twenty minutes, having missed the parade.",
            "mild_failure": "The nurse takes your temperature. It is perfectly normal.",
            "failure": "The nurse sees through you, and you are made to judge the costumes.",
            "critical_failure": "The nurse is dressed as a pirate. You have to tell the truth to a pirate.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "happiness": "-XS"},
        },
        {
            "label": "Wear your costume from the school play",
            "description": "It's still at the bottom of your locker.",
            "critical_success": "You do one speech from the play in the corridor. The form tutor hands over the prize before you've finished.",
            "success": "A proper costume among cardboard ones. You win 'most creative effort' with no effort at all.",
            "mild_success": "It's crumpled and smells of locker, but it counts.",
            "mild_failure": "Nobody can tell which book it is. Neither, any more, can you.",
            "failure": "It has shrunk, or you have grown. Something rips during registration.",
            "critical_failure": "The drama teacher spots it and wants to know why it was never returned. You owe a term of scene painting.",
            "conditions": {
                "happened": [
                    {"event": "school_play", "option": "audition_for_the_lead", "outcome": "win"}
                ]
            },
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
