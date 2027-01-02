# The Dripping Tap

EVENT = {
    "id": "home_dripping_tap",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Drip",
    "description": (
        "The bathroom tap has started to drip. It is not loud. It is perfectly timed, though, about every four seconds, "
        "and you have started to hear it from the other room, then from the other house, then in your dreams.\n\n"
        "It is two in the morning. Plink. Plink. Plink."
    ),
    "options": [
        {
            "label": "Fix it yourself",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "disaster_start_dripping_pipe",
                                "option": "fix_it_yourself",
                                "outcome": "win",
                            },
                        ],
                    },
                    "mild_failure": "You've fixed one drip before, under this very sink. This one hasn't heard about it.",
                    "success": "You fixed the pipe under the sink. A tap holds no fear for you now. Done in a minute.",
                    "critical_success": "Two drips, two wins. You write 'plumber' in big letters on your CV.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "disaster_start_dripping_pipe",
                                "option": "fix_it_yourself",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "mild_failure": "You remember the flood. Your hands shake, and the drip only slows.",
                    "failure": "The handle comes off in your hand, just like the pipe did. You know this feeling. You hate this feeling.",
                    "success": "After the business with the flood, you turn the water off first. A quick tweak and it's done. You're learning.",
                },
            ],
            "description": "How hard can a washer be?",
            "critical_success": "You replace the washer with a satisfying twist and the silence is glorious. You feel like a person who understands plumbing.",
            "success": "A quick tweak with a spanner and the drip stops. You go back to bed with a small, steady glow of pride.",
            "mild_success": "The drip slows to a gentle one every ten seconds. You decide this is progress.",
            "mild_failure": "You turn the wrong thing and the tap now drips from the other end as well. Two taps, one rhythm.",
            "failure": "The tap handle comes off in your hand. Water drips merrily through the hole.",
            "critical_failure": "The water shoots up, hits the ceiling and comes back down. You are standing in the middle of your own small indoor rainstorm.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"stress": "-S", "happiness": "+S", "money": "-XS"},
        },
        {
            "label": "Tie a flannel round it",
            "description": "A trick from a very old film.",
            "critical_success": "The flannel muffles the drip into a soft pat. It is so gentle you fall asleep in minutes and sleep better than ever.",
            "success": "The flannel does the trick. The drip is quiet and the night is yours again.",
            "mild_success": "The drip is quieter but still audible. At least now it sounds like a tiny, sad drum.",
            "mild_failure": "The flannel gets soggy and slips off. You tie it again with a hair band and wonder what you are doing with your life.",
            "failure": "The flannel catches the drip and then drips on the floor in a different place. You can tell it is trying.",
            "critical_failure": "The flannel is waterlogged by morning and the bathroom floor is wet. You slip on it, quite gently, and the tap goes 'plink'.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-XS", "happiness": "+XS"},
        },
        {
            "label": "Call a plumber in the morning",
            "description": "Let a professional take the drip.",
            "critical_success": "The plumber turns up early, fixes it in two minutes and knocks a bit off the bill. You offer him tea and he says it is the best he has had all week.",
            "success": "The plumber fixes the tap and gives a short talk on washers. The bill is fair and the silence is fine.",
            "mild_success": "The plumber fixes it, but the bill has an item on it called 'call-out and general sighing'.",
            "mild_failure": "The plumber is booked up for a week. You spend the meantime with a bowl under the tap and a loud, ticking mind.",
            "failure": "The plumber replaces the wrong part and the tap now drips a little faster. He charges for the wrong part.",
            "critical_failure": "The plumber replaces the tap, then the pipe, then finds a second problem. The bill has a lot of numbers on it.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "money": "-M"},
        },
        {
            "label": "Learn to live with it",
            "description": "Find the rhythm. Become the drip.",
            "critical_success": "You find a deep, strange peace in the drip. By morning you feel calmer than you have in years, and you hum in time with it.",
            "success": "After a while the drip becomes a sort of lullaby. You sleep very well, as if next to a quiet river.",
            "mild_success": "You stop noticing it for whole minutes at a time. You feel a tiny bit wiser and very calm.",
            "mild_failure": "You can count the drips in your sleep. Each one is a tiny tap on your forehead.",
            "failure": "You lie awake counting. At three thousand you lose count and have to start again.",
            "critical_failure": "By dawn you have started to talk to the tap. It does not answer, but you feel it is listening and judging.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"stress": "+S", "happiness": "-XS"},
        },
        {
            "label": "Do what you did to the kitchen tap",
            "description": "You've beaten one before.",
            "critical_success": "One quarter turn, total silence, and you go round the whole house looking for another.",
            "success": "Same trick, same result. You're practically a plumber.",
            "mild_success": "It drips in a slower tempo, just like the other one started to.",
            "mild_failure": "This one turns the other way. You find out by getting wet.",
            "failure": "The handle comes off. It's a different sort of tap.",
            "critical_failure": "Both taps start dripping, in harmony, at you.",
            "conditions": {
                "happened": [
                    {
                        "event": "diy_dripping_tap",
                        "option": "fix_it_with_a_spanner",
                        "outcome": "big_win",
                    }
                ]
            },
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
