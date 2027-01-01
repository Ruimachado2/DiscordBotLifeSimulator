# The Annual Board Game

EVENT = {
    "id": "family_board_game",
    "title": "The Annual Board Game",
    "description": (
        "Every year the family plays Uncle Desmond's board game. He "
        "invented it in 1987. It has 400 rules, a spinner that bites and "
        "no known ending. The last game lasted three days.\n\n"
        "Grandad has been in jail on square 19 since the previous Easter. "
        "Desmond hands you the dice like a sacred relic."
    ),
    "options": [
        {
            "label": "Play to win",
            "description": "Learn all 400 rules. Show no mercy.",
            "critical_success": "You become the first person ever to finish the game. Uncle Desmond weeps, hands you his foil crown and retires the board until next year.",
            "success": "You win the round and gain the title 'Lord of the Gravy Square'. It means nothing, and everything.",
            "mild_success": "You get to square 72 before teatime. A family record, apart from Desmond.",
            "mild_failure": "You land on 'THE PIT'. You must now speak only in rhymes until somebody rolls a six.",
            "failure": "The biting spinner bites. Desmond says that's a bonus point. For him.",
            "critical_failure": "You win, and Desmond reveals a 401st rule that makes you lose, go to jail and share a cell with Grandad.",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_crown_of_uncle_desmond"]},
                    "critical_success": "You finish the game again, in the crown. Uncle Desmond weeps, polishes it with his sleeve and goes home to write harder rules.",
                    "success": "You arrive wearing Desmond's own crown. The spinner recognises it and behaves. You win the round.",
                    "mild_failure": "Desmond wants his crown back and has written rule 401 to get it.",
                    "failure": "The spinner doesn't care whose crown you're wearing. It bites.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_vampire_rematch",
                                "option": "play_to_win",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've beaten a man with ninety years of Ludo behind him. Desmond doesn't stand a chance, and you're crowned 'Lord of the Gravy Square'.",
                    "failure": "You play with the icy focus that once saw off a vampire. The spinner isn't undead and isn't impressed. It bites.",
                },
            ],
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "critical_success_sets": {"flags": ["item_crown_of_uncle_desmond"]},
        },
        {
            "label": "Make up your own rules",
            "description": "Desmond does it, why not you?",
            "critical_success": "Your new rules are so good that Desmond adds them to the official rulebook. Your name is in it, in gold pen.",
            "success": "Nobody notices you're inventing rules. You declare yourself winner by 'triple gravy'. It sticks.",
            "mild_success": "Your rules are accepted, but only on the condition that Desmond can veto them. He does, every time but once.",
            "mild_failure": "Desmond catches you and bans you from the spinner for life.",
            "failure": "The family takes sides and the game splits into two games. Both last until New Year.",
            "critical_failure": "Desmond declares you a heretic. Your picture is taken off the family fridge.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Free Grandad from jail",
            "description": "He's been there for months. He's started a garden.",
            "critical_success": "You break Grandad out of square 19 with a daring roll. He hugs you, then leaves to finally use the toilet.",
            "success": "Grandad is free! He celebrates with a sherry and a very long speech about the injustice.",
            "mild_success": "Grandad is let out on parole. He has to report to the spinner every three turns.",
            "mild_failure": "You land in jail too. Grandad is pleased to have company and shows you his tomatoes.",
            "failure": "The spinner bites your hand on the jailbreak. Desmond adds three more years to Grandad's sentence.",
            "critical_failure": "You knock the board over in the escape. Desmond says it means everyone has to start again. Grandad sobs.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "family_grandad_jetpack"}]},
                    "success": "Grandad is free! He celebrates with a sherry and a plan to never be caged again, involving two fire extinguishers.",
                    "mild_success": "Grandad is out on parole, and muttering about the jetpack.",
                    "failure": "The spinner bites on the jailbreak. Grandad says next time he's going out through the roof.",
                }
            ],
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Fake a medical emergency",
            "conduct": "shifty",
            "description": "It's the only way out.",
            "critical_success": "Your fainting is so convincing that the game is cancelled for the year. Desmond sends flowers.",
            "success": "You claim a sudden 'board game allergy'. You spend the evening on the sofa, free.",
            "mild_success": "You're excused, but have to watch from the sofa as 'moral support'.",
            "mild_failure": "Desmond says the rules cover this: you play from the sofa, on speaker.",
            "failure": "Your aunt is a nurse. She sees through it immediately and makes you play two pieces.",
            "critical_failure": "A real ambulance comes. The paramedics see the game, sit down and join in.",
            "critical_failure_effects": {"social": -25},
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Invoke the crown's privilege",
            "description": "Rule 388: the crown wearer may end the game.",
            "conditions": {"flags": ["item_crown_of_uncle_desmond"]},
            "critical_success": "You end a game that has run since 1987. There is a stunned silence, then the family carries you round the room. Grandad is free until at least Easter.",
            "success": "The game is over before tea. Nobody knows what to do with the evening, so you all just chat.",
            "mild_success": "The game ends for one hour, then restarts.",
            "mild_failure": "Desmond finds rule 389, which cancels rule 388.",
            "failure": "The spinner does not accept the ruling.",
            "critical_failure": "Desmond declares a mutiny and the whole family chases you for the crown.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
    ],
}
