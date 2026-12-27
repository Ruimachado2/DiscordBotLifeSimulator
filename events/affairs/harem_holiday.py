# The Harem Holiday: three or more lovers, one summer

EVENT = {
    "id": "affair_harem_holiday",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"lovers": {"min": 3}},
    "weight": 0.5,
    "title": "The Harem Holiday",
    "description": (
        "Every one of your lovers wants a summer holiday with you. All in "
        "August. Your travel agent has stopped returning your calls and "
        "has started calling you 'the sultan'.\n\n"
        "You count the weeks. There are not enough weeks."
    ),
    "options": [
        {
            "label": "One big villa for everyone",
            "description": "One pool. Many sun loungers. Hopefully enough.",
            "critical_success": "The villa holiday is legendary. Everyone gets on, there's a talent show, and the photos go straight into a framed collage on your wall.",
            "success": "A week in a villa with all of them. Tense on day one, wonderful by day three.",
            "mild_success": "The villa is fun, apart from the daily war over sun loungers. Everyone survives.",
            "mild_failure": "There are only three sun loungers. {lover} flies home early and doesn't come back to you.",
            "failure": "A fight over the last pain au chocolat splits the group. {lover} leaves the holiday, and you.",
            "critical_failure": "The villa floods, the rota collapses and {lover} leaves you for the pool cleaner.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+M", "money": "-L"},
            "failure_effects": {"happiness": "-M", "stress": "+M"},
            "failure_sets": {"lovers": "-1"},
            "critical_failure_sets": {"flags": ["mood_heartbroken"]},
        },
        {
            "label": "Back-to-back holidays",
            "description": "A different beach every week. Bring sun cream.",
            "critical_success": "You do it: four beaches, four weeks, no mix-ups. You come home very tanned and very tired.",
            "success": "Week after week of beaches. Everyone gets their holiday; you get a strange tan.",
            "mild_success": "It works, mostly. You call one of them by the wrong name in Portugal, once.",
            "mild_failure": "You send {lover} a postcard from the wrong country. They work it out and end things.",
            "failure": "By week three you're so tired you fall asleep at dinner. {lover} ends it on the spot.",
            "critical_failure": "Two of the holidays are at the same resort. On the same week. {lover} leaves you on the beach, in front of a lifeguard. You are mortified.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "affair_the_rota",
                                "option": "make_a_colour_coded_calendar",
                                "outcome": "win",
                            }
                        ]
                    },
                    "critical_success": "The colour-coded calendar gets its finest hour. Every week runs like clockwork and you come home rested, somehow.",
                    "success": "You simply open the colour-coded calendar and book August by colour. Everyone gets their holiday; you get a strange tan.",
                    "mild_success": "The calendar holds, apart from the week two colours share a ferry.",
                    "failure": "The calendar says one thing and your booking says another. You fall asleep at dinner and {lover} ends it on the spot.",
                }
            ],
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "money": "-M", "stress": "+M"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"lovers": "-1"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Say you can't get away",
            "conduct": "shifty",
            "key": "say_work_won_t_let_you_go",
            "description": "Blame a busy week. Nobody can argue with a busy week.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "All of them turn up at your door to 'surprise' you. At the same time. The whole street asks for an explanation. You are mortified.",
                    "failure": "{lover} turns up at your door to 'surprise' you and finds you in the middle of packing for someone else.",
                    "mild_failure": "{lover} rings your mum to check. Awkward.",
                },
            ],
            "critical_success": "Everyone believes you, and they all send you care packages. You have a lovely, quiet August.",
            "success": "They grumble, but they believe you. A peaceful summer at home.",
            "mild_success": "They believe you, but {lover} keeps sending pictures from the beach. Pointedly.",
            "mild_failure": "{lover} rings your boss to check. Awkward.",
            "failure": "{lover} turns up at your work to 'surprise' you and finds it closed for the summer.",
            "critical_failure": "All of them turn up at your work to 'surprise' you. At the same time. Your boss asks for an explanation. You are mortified.",
            "performance_lost": {"critical_failure": "-M", "failure": "-S", "mild_failure": "-XS"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Stay home with a paddling pool",
            "description": "Invite everyone. Bring your own towel.",
            "critical_success": "The paddling pool party is the best day of the summer. The neighbours ask to join.",
            "success": "A sunny afternoon in a paddling pool with everyone you love. Cheap and cheerful.",
            "mild_success": "It's a bit cramped in the pool, but there are ice lollies.",
            "mild_failure": "It rains. Everyone stands in the pool anyway, damp and quiet.",
            "failure": "The pool bursts. Everyone goes home wet and grumpy.",
            "critical_failure": "The pool bursts, floods the neighbour's garden, and the neighbour is your boss.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "The pool bursts and floods the neighbour's garden, and the neighbour is the sort who keeps receipts.",
                }
            ],
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "standing": {
                "critical_failure": {"neighbours": "-1"},
                "critical_success": {"neighbours": "+1"},
            },
        },
    ],
}
