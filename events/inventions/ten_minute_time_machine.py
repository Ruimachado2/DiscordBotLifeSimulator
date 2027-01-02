# The Ten-Minute Time Machine

EVENT = {
    "id": "invent_ten_minute_time_machine",
    "title": "The Ten-Minute Time Machine",
    "description": (
        "You've built a time machine out of a fridge, a bike pump and an "
        "old alarm clock. It works perfectly, except that it only goes "
        "back exactly ten minutes.\n\n"
        "There are already three of you in the kitchen. One of you is "
        "eating your sandwich. Another is shouting 'DON'T PRESS IT'."
    ),
    "stages": ["young_adult", "adult"],
    "options": [
        {
            "label": "Use it to win an argument",
            "description": "Go back. Think of the perfect answer. Return.",
            "critical_success": "You win every argument you'll ever have. Your clever answers become famous. People repeat them at parties.",
            "success": "You go back and say the perfect thing. Your opponent is speechless. Victory tastes sweet.",
            "mild_success": "You think of a clever answer, go back, and it's only slightly better.",
            "mild_failure": "You go back and lose the argument again, worse, in exactly the same way.",
            "failure": "You go back too many times. Everyone in the room is now you. You're all arguing.",
            "critical_failure": "You go back so many times you lose track of which you is real. The others vote you out of the kitchen.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "sets": {"flags": ["mood_smug"]},
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "On your third try, you have the perfect reply ready. {partner} is speechless. You feel wonderful for ten whole minutes.",
                    "failure": "{partner} now has four of you to be cross with, and manages it easily.",
                    "mild_failure": "{partner} says 'you've already said that'. They're not even in the machine.",
                }
            ],
            "critical_failure_effects": {"stress": 35, "social": -20},
        },
        {
            "label": "Use it to always catch the bus",
            "description": "Never be late again.",
            "critical_success": "You're never late again. Your boss promotes you for 'uncanny punctuality'.",
            "success": "You catch the bus every day this week. Life feels very smooth.",
            "mild_success": "You catch the bus, but you keep meeting yourself at the bus stop. It's awkward.",
            "mild_failure": "You catch it ten minutes early, which is just as bad. It's cold.",
            "failure": "You meet yourself on the bus and get into a row over the seat. Both of you are thrown off.",
            "critical_failure": "The bus driver is also you. You're not sure how. You're all late.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_success": "You're never late again. The town paper praises your 'uncanny punctuality'.",
                }
            ],
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-L"},
        },
        {
            "label": "Try to make it go back further",
            "description": "Ten minutes is a start. What about ten years?",
            "critical_success": "It goes back exactly ten years and you buy some shares in a company that makes squeaky ducks. You come back very rich.",
            "success": "You get it to go back a whole hour. You re-watch the end of a match and know the score. You win a small bet.",
            "mild_success": "Eleven minutes. Progress, technically.",
            "mild_failure": "It goes forward ten minutes instead. You miss your own lunch.",
            "failure": "The fridge explodes in a flash of light. You lose your eyebrows and an afternoon.",
            "critical_failure": "It sends you back to Tuesday, and you have to live through Tuesday again. It was a bad Tuesday.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "money_lost": {"failure": "-S"},
            "effects": {"intelligence": "+L", "happiness": "+M"},
            "failure_effects": {"health": -20, "stress": 20},
            "critical_success_effects": {"money": 2000},
            "money_gained": {"success": "+S"},
            "critical_failure_effects": {"stress": 30},
        },
        {
            "label": "Turn it back into a fridge",
            "description": "Time travel is a lot of washing-up.",
            "critical_success": "It becomes the best fridge in the world. Food in it stays fresh forever. Literally forever.",
            "success": "It's a fridge again. The extra yous fade away politely. Peace returns.",
            "mild_success": "It's a fridge, but the milk keeps going off ten minutes before you open it.",
            "mild_failure": "One extra you refuses to leave. They're sleeping on the sofa.",
            "failure": "The extra you takes over your job, your friends and your side of the bed.",
            "critical_failure": "Ten minutes ago, you decided not to switch it off. Now you've done it, and also haven't.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "failure": "The extra you takes over your hobbies, your friends and your side of the bed.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_clone_machine",
                                "option": "fight_the_clone_for_your_identity",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've had enough spare yous to last a lifetime. It's a fridge again, and nobody has a firmer handshake than you.",
                    "failure": "The extra you has heard about Wales and asks for the train times.",
                    "critical_failure": "The extra you and the old clone have been writing to each other.",
                },
            ],
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
    ],
}
