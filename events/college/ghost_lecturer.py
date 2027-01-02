# The Lecturer Who Died in 1872

EVENT = {
    "id": "college_ghost_lecturer",
    "stages": ["young_adult"],
    "title": "The Lecturer Who Died in 1872",
    "description": (
        "Your nine o'clock lecture is given by Professor Ashworth-Pye, who died in 1872 and still keeps teaching. He floats a little above the stage and finds the projector very hard to use.\n\nHis exams are known to be very hard. His office hours, when students can visit him, are at midnight."
    ),
    "conditions": {
        "flags": ["student"],
        "not_happened": [
            {"event": "college_ghost_lecturer", "option": "help_him_move_on", "outcome": "win"}
        ],
    },
    "options": [
        {
            "label": "Go to his midnight office hours",
            "description": "Bring a torch and a sensible question.",
            "critical_success": "The professor is delighted to have a visitor. He tells you everything that will be on the exam and a few things about the afterlife.",
            "success": "A spooky but genuinely useful chat. He's actually a lovely ghost.",
            "mild_success": "You learn a lot, but he talks for six hours and you miss breakfast.",
            "mild_failure": "He forgets you're alive and keeps trying to hand you things you can't hold.",
            "failure": "The office is in the old wing. You get lost, and spend the night in a broom cupboard that hums.",
            "critical_failure": "He gets so excited he walks straight through you. You won't be warm again until March.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+L", "stress": "+S", "academics": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "haunted",
                        ],
                    },
                    "success": "Your own ghost tags along. The two of them talk patches for an hour and Professor Ashworth-Pye gives you extra marks for bringing company.",
                    "mild_success": "Your ghost and the professor bicker over the chairs. You get a few useful notes in between.",
                    "failure": "Your ghost and the professor fall out over whose patch the office is. Everything on the desk ends up on you.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_night_watch",
                                "option": "sit_up_all_night",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've sat up all night with an otter. A professor who talks back is a treat.",
                },
            ],
        },
        {
            "label": "Sit in the front row and ask hard questions",
            "description": "Impress him. Or annoy him into the next world.",
            "critical_success": "He's so impressed he floats down and shakes your hand. You feel a chill and a great deal of respect.",
            "success": "He calls you 'a promising young scholar'. Everyone turns round to look at you.",
            "mild_success": "He answers your question in Latin. You nod as if you understood.",
            "mild_failure": "He decides your question is 'impertinent' and rattles his chains at you.",
            "failure": "He sets the whole class extra homework, and they all know it was you.",
            "critical_failure": "He's so offended that he haunts your room for a week, marking your shopping lists in red.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+L", "social": "+S", "academics": "+M"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Help him rest in peace",
            "key": "help_him_move_on",
            "conduct": "kind",
            "description": "He's been teaching for 150 years. He deserves a rest.",
            "critical_success": "You find his unfinished work, finish it for him, and he floats away into the light with a happy little wave. The department gives you a prize with a proper cheque.",
            "success": "He thanks you, gives his last lecture and floats away peacefully. There's a lovely, cold silence.",
            "mild_success": "He agrees to move on 'after the exams'. It's a start.",
            "mild_failure": "He's offended. He wants to teach for another 150 years.",
            "failure": "He moves on and is replaced by a much worse, much more alive lecturer.",
            "critical_failure": "He moves on, but into you. You now lecture on Victorian geology in your sleep.",
            "checks": {"social": 1, "intelligence": 1},
            "critical_success_effects": {"money": 200},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Skip his lectures",
            "description": "The notes are online. Probably.",
            "critical_success": "Your friend's notes are excellent and you sleep until ten every day. Bliss.",
            "success": "Lots of extra sleep and the notes are fine.",
            "mild_success": "The notes are a bit patchy, but you get by.",
            "mild_failure": "The notes are written in a sort of Victorian shorthand. You can't read a word.",
            "failure": "The professor notices. He starts appearing in your bedroom mirror to check you are there.",
            "critical_failure": "He fails you because you're never there and writes 'SEE ME' on your steamy bathroom window.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"intelligence": "-S"},
        },
    ],
}
