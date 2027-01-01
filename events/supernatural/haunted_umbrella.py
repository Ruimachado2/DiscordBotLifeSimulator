# An umbrella that only opens indoors

EVENT = {
    "id": "super_haunted_umbrella",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Umbrella Has Opinions",
    "description": (
        "The umbrella in the hall stand has been opening itself indoors. Only "
        "indoors. Only when someone says something rude about the weather. Outside, "
        "in actual rain, it stays tightly shut and sulks.\n\n"
        "It's raining sideways today. The umbrella is next to the door. It is not "
        "making eye contact."
    ),
    "options": [
        {
            "label": "Apologise to the umbrella",
            "conduct": "kind",
            "description": "It's probably just hurt.",
            "critical_success": "The umbrella opens gently, and stays dry and sturdy in a gale all the way to work. A passing stranger says it's the nicest brolly they've ever seen.",
            "success": "It lets you carry it out and opens at once in the rain. It's a bit smug about it all, though.",
            "mild_success": "It stays open for most of the walk, though it tips a little puddle down your neck at the corner.",
            "mild_failure": "It opens halfway and leaves you in a half-umbrella state. One shoulder is dry and the other isn't.",
            "failure": "It opens and shuts every few steps, as if it's thinking about it. You get wet in installments.",
            "critical_failure": "It flips inside out and tries to leave without you. You walk to work holding a bare handle with great dignity.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "It flips inside out and tries to leave without you. You walk to the shops holding a bare handle with great dignity.",
                    "critical_success": "The umbrella opens gently, and stays dry and sturdy in a gale all the way to town. A passing stranger says it's the nicest brolly they've ever seen.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Buy a new umbrella",
            "description": "Move on. The old one can think about what it's done.",
            "critical_success": "The new umbrella is perfect, and the shop has a sale. You even find a spare in the bargain bin for the next time you lose one.",
            "success": "A decent new brolly, no personality at all, and you love it. The old one watches from the hall stand.",
            "mild_success": "You buy a cheap one, and it keeps the worst off. Mostly.",
            "mild_failure": "The new umbrella is fine until you get home, when it opens indoors out of what feels like solidarity.",
            "failure": "The new brolly breaks within an hour, and the old umbrella opens itself in the hall, quite loudly, with what you would call satisfaction.",
            "critical_failure": "The new umbrella opens itself indoors as well. Both umbrellas now do it together, like a very damp chorus.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "happiness": "+XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "invent_follow_me_umbrella"}]},
                    "success": "A plain one, no personality, no propellers. After the flying one you never knew how much you wanted that.",
                    "failure": "The hall umbrella opens itself at the newcomer, who has no propellers and no answer. It doesn't last the hour.",
                }
            ],
        },
        {
            "label": "Walk out in the rain, no umbrella",
            "description": "Brave. A bit soggy.",
            "critical_success": "You get soaked but, halfway to work, the rain turns into a short sparkle of sunshine and a rainbow. You feel alive, and the whole bus sees it.",
            "success": "You get wet, but you can feel the fresh air and it's quite invigorating. You dry out quickly.",
            "mild_success": "You arrive damp but cheerful, with only one soggy sock to your name.",
            "mild_failure": "You squelch the whole way. A man at the bus stop says 'you've forgotten your umbrella'. You hadn't.",
            "failure": "You get properly drenched and start to sneeze. Back home, the umbrella is open in the hall as if to say it told you so.",
            "critical_failure": "You catch the worst rain of the year and a bus drives through a puddle beside you. At home, the umbrella is open and looks pleased.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_success": "You get soaked but, halfway there, the rain turns into a short sparkle of sunshine and a rainbow. You feel alive, and the whole bus sees it.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_one_sided_rain",
                                "option": "dance_in_it",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've danced in worse. You stride off singing while the umbrella sulks on the hook.",
                    "failure": "You try a little dance and go over on a drain cover. The umbrella laughs.",
                },
            ],
            "checks": {"health": 1, "fitness": 1},
            "effects": {"fitness": "+XS", "stress": "+XS"},
            "critical_failure_effects": {"health": -20, "happiness": -20},
        },
        {
            "label": "Say nice things about the weather",
            "description": "It's lovely. Wonderful. Positively tropical.",
            "critical_success": "The umbrella opens, flutters, and lets out a long satisfied sigh. For the rest of the day the rain avoids you on purpose.",
            "success": "The umbrella settles down, and you leave dry. The weather outside seems to be listening.",
            "mild_success": "Your gushing helps a bit. The umbrella opens a little in the porch, but it stays dry.",
            "mild_failure": "The umbrella clearly doesn't believe you, but it opens anyway, out of politeness.",
            "failure": "You say it's a 'delightful drizzle' and the umbrella shoots open in your face. It's a bit much.",
            "critical_failure": "You call the weather 'nice' in the middle of a hailstorm and the umbrella leaves through the window.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "social": "+XS"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
