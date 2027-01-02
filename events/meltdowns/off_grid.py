# A meltdown that ends in the woods.

EVENT = {
    "id": "meltdown_off_grid",
    "title": "Gone Off-Grid",
    "description": (
        "MELTDOWN. You've had enough of all of it. Without really deciding to, you've "
        "packed a rucksack, turned off your phone and got on a bus to the end of the line.\n\n"
        "There's a forest. There's a hill. There's nobody asking you for anything."
    ),
    "meltdown": True,
    "no_tokens": True,
    "options": [
        {
            "label": "Live in the woods for a week",
            "description": "Berries. Stars. Freedom.",
            "critical_success": "You live in the woods for a week and come back a new person: calm, wise and with an excellent beard of moss. Everyone says you're glowing.",
            "success": "A week of trees and quiet. You come home rested, sunburnt and very good at making fires.",
            "mild_success": "You last four days, which is three more than anyone expected. You come back calmer, and with ticks.",
            "mild_failure": "It rains every day. You come home damp, but your inbox is somehow worse.",
            "failure": "You get lost on the first night and spend the week trying to find the bus stop. Your job is not pleased.",
            "critical_failure": "You eat the wrong berries and spend the week talking to a badger. The badger is not impressed.",
            "performance_lost": {"failure": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "failure": "You get lost on the first night and spend the week trying to find the bus stop. Your family are not pleased.",
                }
            ],
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"stress": "-XL", "health": "+S", "money": "-S"},
            "failure_effects": {"health": -20, "stress": 20},
            "deadly": "Left normal life during a breakdown and never quite came back",
        },
        {
            "label": "Climb the hill and shout",
            "description": "Let the valley hear it.",
            "critical_success": "You shout from the top of the hill and the echo shouts back. It's the most freeing moment of your life.",
            "success": "You shout everything into the wind. The wind takes it. You walk down the hill lighter.",
            "mild_success": "You shout, and a group of hikers shouts back in support. Weird, but nice.",
            "mild_failure": "You shout. A farmer shouts back, telling you to get off his hill.",
            "failure": "You trip on the way up and roll back down. The shouting happens on the way.",
            "critical_failure": "Your shout starts a small landslide. Nobody is hurt, but you're on the regional news.",
            "checks": {"health": 1},
            "effects": {"stress": "-L", "fitness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "You shout everything into the wind. When you've done, {partner} is at the bottom with a blanket and a flask.",
                    "failure": "You roll back down, shouting. {partner}, who followed the bus, watches all of it.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "meltdown_off_grid",
                                "option": "climb_the_hill_and_shout",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It's your hill now. You shout everything into the wind and walk down lighter.",
                    "mild_failure": "A farmer shouts back to say that it's still his hill.",
                },
            ],
        },
        {
            "label": "Turn your phone back on",
            "description": "Just to check. Just once.",
            "critical_success": "Your friends have noticed you're gone and sent the kindest messages. You cry happy tears on a log and go home to them.",
            "success": "A friend calls straight away and calms you down gently. You catch the next bus home.",
            "mild_success": "You have twenty messages. Nineteen are worried friends. One is a pizza offer. Both help.",
            "mild_failure": "You turn it on and the first thing you see is a work email. You turn it off again, worse.",
            "failure": "Your phone has no signal and four per cent battery. You use it all trying to find signal.",
            "critical_failure": "You drop your phone into a stream while turning it on. It floats away, still buzzing.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "mild_failure": "You turn it on and the first thing you see is a reminder from the dentist. You turn it off again, worse.",
                },
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} has rung eleven times. They calm you down gently and stay on the line until the bus comes.",
                    "mild_success": "{friend}'s messages are waiting, mostly pictures of their lunch. It's enough to get you home.",
                    "failure": "One message from {friend} loads, 'where are y', and then the battery dies.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-L"},
        },
        {
            "label": "Get straight back on the bus",
            "description": "What are you doing? Go home.",
            "critical_success": "On the bus home you have a long chat with a wise old lady who gives you a toffee and the perfect advice. Everything is going to be fine.",
            "success": "You go home, have a bath and an early night. The meltdown passes.",
            "mild_success": "You get home safe. It was a strange day, but a quiet one.",
            "mild_failure": "The last bus has gone. You spend the night in the bus shelter with a fox.",
            "failure": "You get on the wrong bus and end up somewhere even more remote. It takes two days to get home.",
            "critical_failure": "The bus breaks down in the middle of nowhere. The driver also has a meltdown. You comfort him.",
            "critical_failure_effects": {"stress": 30},
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20, "money": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_route_with_your_name",
                                "option": "cut_the_ribbon",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It's the route with your name on. The driver takes you home personally, you have a bath and the meltdown passes.",
                    "failure": "Even the bus with your name on it goes the wrong way. It takes two days to get home.",
                },
            ],
        },
        {
            "label": "Turn up on your old mentor's doorstep",
            "description": "They did say any time.",
            "critical_failure": "Your mentor has moved. The new people let you shout in their garden for a while, then ring someone.",
            "failure": "Your mentor is out. You wait on the step in the drizzle and get worse.",
            "mild_failure": "Your mentor listens, then talks about their knees for an hour. You're calmer, out of boredom.",
            "mild_success": "Your mentor makes you toast and doesn't ask anything. It helps.",
            "success": "Your mentor says they did exactly this once, further up the same hill. You go home lighter.",
            "critical_success": "Your mentor tells you the one thing they never told anyone, and suddenly your whole week looks small and fixable.",
            "conditions": {"cast": {"mentor": "met"}},
            "checks": {"social": 1},
            "effects": {"stress": "-L", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
