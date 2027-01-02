# Maurice the amateur magician and a trick that goes badly wrong (or right).

EVENT = {
    "id": "cast_magician_pick_a_card",
    "title": "Pick a Card",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"cast": {"magician": "unmet"}},
    "description": "At the bus stop, a man in a squashed top hat fans out a pack of cards and drops most of it. A dove looks out of his sleeve.\n\n'{magician}, amateur magician,' he says. 'Pick one. Any one. Not that one, it's sticky.'",
    "options": [
        {
            "label": "Pick a card",
            "description": "There's no bus yet anyway.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "family_room_sold"}]},
                    "success": "He peers at you. 'The box room!' he cries. He guesses your card wrong, for old times' sake, and you part great friends.",
                    "mild_success": "'Didn't you used to have a lovely box room?' he says, and guesses your card on the fifth go.",
                }
            ],
            "critical_success": "He gets it wrong, sneezes, and every cash machine across the road pushes out notes with your card on. The bank says keep them.",
            "success": "He finds your card in your own shoe. He is far more astonished than you are.",
            "mild_success": "He finds your card on the third go. You clap, and he goes pink.",
            "mild_failure": "Your card was the seven of hearts. He produces a bus ticket.",
            "failure": "He makes your card vanish, along with your bus fare.",
            "critical_failure": "The trick sets fire to the bus shelter, and somehow you're the one asked to pay.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-XS", "critical_failure": "-M"},
            "sets": {"cast": {"magician": "+1"}},
            "failure_sets": {"cast": {"magician": "-1"}},
        },
        {
            "label": "Show him a trick instead",
            "description": "Somebody has to.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "family_room_sold",
                                "option": "become_a_magician_s_apprentice",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You do a trick he taught you back when you argued about the bedroom. 'My own pupil,' he whispers, and has to sit down.",
                    "mild_success": "You do one of his own old tricks, a bit rustily. He recognises it and is thrilled.",
                }
            ],
            "critical_success": "Your trick is so good that {magician} takes off his hat to you, and a month's worth of lost coins falls out of it into your hands.",
            "success": "He watches, open-mouthed, and writes it down on a dove.",
            "mild_success": "It half works. He says that's better than his average.",
            "mild_failure": "You drop the coin down a drain. He offers sincere professional sympathy.",
            "failure": "He insists on 'improving' your trick and you miss your bus.",
            "critical_failure": "Your trick and his trick meet in the middle. Your shoes are now doves, and new shoes aren't cheap.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "sets": {"cast": {"magician": "+2"}},
            "failure_sets": {"cast": {"magician": "-1"}},
        },
        {
            "label": "Help catch the dove",
            "description": "It's making a break for it.",
            "critical_success": "The dove lands on your head and lays a silver egg. {magician} says it's only ever laid ordinary ones, and lets you keep it to sell.",
            "success": "You scoop it up gently. {magician} is so grateful he pulls you a bunch of flowers from nowhere.",
            "mild_success": "You catch it, and it leaves a souvenir on your sleeve.",
            "mild_failure": "The dove gets on the bus. You don't.",
            "failure": "You trip over his case of tricks and get tangled in forty scarves.",
            "critical_failure": "You dive for the dove and land in his vanishing box. The lid shuts. {magician} admits he has never once learnt the second half.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S", "fitness": "+S"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+M"},
            "sets": {"cast": {"magician": "+1"}},
            "failure_sets": {"cast": {"magician": "-1"}},
            "deadly": "Vanished for good by a box meant for doves",
        },
        {
            "label": "Study the timetable very hard",
            "description": "No eye contact.",
            "critical_success": "He takes the hint so gracefully that he conjures you an empty bus, straight to your door.",
            "success": "He moves on to a pensioner. You have a peaceful wait.",
            "mild_success": "He does the trick at you anyway, but quietly.",
            "mild_failure": "He makes the timetable vanish.",
            "failure": "He follows you on to the bus, still asking.",
            "critical_failure": "He makes the bus vanish. It doesn't come back, and you walk home in the rain.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"cast": {"magician": "-1"}},
        },
    ],
}
