# The Pigeon in the Lecture Hall

EVENT = {
    "id": "college_lecture_hall_pigeon",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Pigeon in the Lecture Hall",
    "description": (
        "Halfway through a lecture on the economics of import taxes, a pigeon walks in through the side door. It takes a seat on the third row and looks at the slides.\n\nThe lecturer carries on. A student next to you whispers that it came last week as well."
    ),
    "options": [
        {
            "label": "Take notes next to it",
            "description": "It looks like it knows its stuff.",
            "critical_success": "The pigeon nods at key points. You copy its timing and ace the next quiz. You never mention it to anyone.",
            "success": "Sharing a bench with the pigeon sharpens your focus. Your notes are excellent.",
            "mild_success": "You get most of the lecture down. The pigeon coos at the interesting bits.",
            "mild_failure": "You spend more time watching the pigeon than the slides. It is very absorbing.",
            "failure": "The pigeon pecks your biscuit and you stop following the lesson completely.",
            "critical_failure": "The pigeon does a poo on your notes. The ink runs, and your hopes go with it.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
        },
        {
            "label": "Try to get it outside",
            "key": "try_to_usher_it_out",
            "description": "With a name badge and good manners.",
            "critical_success": "The pigeon leaves with dignity and a short bow. The room applauds you, and the lecturer thanks you by name.",
            "success": "You steer it to the door. It goes, a little offended but gone.",
            "mild_success": "It exits by the window instead, which is a fair compromise.",
            "mild_failure": "It hops further in, and now two rows are chasing it.",
            "failure": "The pigeon flaps across the room and knocks over a projector. You get the blame.",
            "critical_failure": "The pigeon lands on the lecturer's head. You are asked to leave, and so is the pigeon.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"social": "+S", "stress": "+XS"},
        },
        {
            "label": "Ask it a question at question time",
            "key": "ask_it_a_question_in_the_q_and_a",
            "description": "Fair is fair.",
            "critical_success": "The pigeon coos, and the lecturer solemnly says 'an astute point'. The whole hall decides it was a brilliant answer.",
            "success": "The room laughs, but kindly. You become a minor celebrity of the economics block.",
            "mild_success": "A few chuckle. The lecturer pretends not to hear and moves on.",
            "mild_failure": "Nobody laughs. The pigeon looks away. You feel strange.",
            "failure": "The lecturer says that questions should be 'relevant, and from students'. You go red.",
            "critical_failure": "The lecturer asks you to explain yourself to the dean. The pigeon is not asked.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
        },
        {
            "label": "Sneak out and leave them to it",
            "conduct": "selfish",
            "description": "It is clearly handling things.",
            "critical_success": "You slip out and find a sunny bench and a free coffee left by someone. It is the best lecture you ever skipped.",
            "success": "You have a good nap on the university lawn. Missing the lecture costs you very little.",
            "mild_success": "You leave unnoticed and catch up from a friend's notes.",
            "mild_failure": "The door squeaks and the pigeon turns to look. Nobody else does.",
            "failure": "A seminar leader catches you in the corridor and asks which lecture you were skipping.",
            "critical_failure": "The attendance register reveals your absence. The pigeon was marked present.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "intelligence": "-XS"},
        },
        {
            "label": "Say hello, as you did for the census",
            "key": "greet_it_by_name_from_the_census",
            "description": "You never forget a pigeon.",
            "critical_success": "It remembers you. It passes you its notes, which cover the whole term and are flawless.",
            "success": "It shuffles up to make room, and shares its notes.",
            "mild_success": "It nods, coolly. You did ask it about local services for a very long time.",
            "mild_failure": "You get the name wrong.",
            "failure": "It remembers being written down as two pigeons.",
            "critical_failure": "It was the official money checker. It asks, loudly, about your numbers.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "intelligence": "+M",
                "academics": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "conditions": {
                "happened": [
                    {
                        "event": "job_pigeon_census",
                    },
                ],
                "not_happened": [{"event": "job_pigeon_census", "option": "make_the_numbers_up"}],
            },
        },
    ],
}
