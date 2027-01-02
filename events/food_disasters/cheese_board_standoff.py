# The Last Bit of Brie

EVENT = {
    "id": "food_cheese_board_standoff",
    "title": "The Last Bit of Brie",
    "description": "The party is winding down. On the cheese board there is one last wedge of brie, ripe, glossy and perfect. You and a stranger in a corduroy jacket have both noticed it at the same moment.\n\nNeither of you moves. Behind you, somebody puts on a soft, dramatic song.",
    "options": [
        {
            "label": "Take it with confidence",
            "description": "A bold move. The brie is yours.",
            "critical_failure": "You take the brie, but the cracker snaps and the wedge shoots across the room into a plant pot. The corduroy man gets it.",
            "failure": "You grab it, but the corduroy man grabs it too. A brief, awkward tug-of-war ends with brie on both your sleeves.",
            "mild_failure": "You take the brie and the corduroy man gives you a look that says he'll remember this at the next party.",
            "mild_success": "You take the brie with a smile and cut half for the stranger. A friendly nod is exchanged.",
            "success": "You take the brie and the corduroy man applauds. 'Well played,' he says. You get a good chat about cheese.",
            "critical_success": "You take the brie and the whole party applauds. The corduroy man offers you his cracker as a prize.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_breakfast_buffet_war",
                                "option": "snatch_the_sausage",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You have won a sausage under pressure. The brie is child's play and the corduroy man applauds.",
                }
            ],
        },
        {
            "label": "Offer it to the stranger",
            "description": "Be gracious. Be a better person.",
            "critical_failure": "The stranger accepts it with great delight and eats the whole wedge. Then he asks you to hold his coat, and vanishes.",
            "failure": "The stranger refuses, you refuse, and the brie sits there. In the end, a dog takes it.",
            "mild_failure": "The stranger accepts, but you feel your generosity is not quite appreciated. A little cold shoulder follows.",
            "mild_success": "The stranger accepts and thanks you. You share a cracker and a few jokes.",
            "success": "The stranger accepts and introduces you to his friends, who are all very good company and very fond of brie.",
            "critical_success": "The stranger turns out to be the man who sells the host cheese, and he gives you a block of the good stuff to take home. Being kind paid off.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Split it with a knife",
            "description": "The fair, mathematical thing to do.",
            "critical_failure": "You cut the brie into two unequal parts and the stranger sees. A short argument over millimetres begins, and the brie is wasted.",
            "failure": "The knife slips and cuts the brie into three. Nobody knows what to do with the third bit.",
            "mild_failure": "You manage a decent split, but the stranger glares at yours. It might be a fraction larger.",
            "mild_success": "You split the brie, and each of you gets a fair half. You eat in thoughtful silence.",
            "success": "You cut the brie exactly in half. The stranger is impressed and says you should be an engineer.",
            "critical_success": "The split is so perfect that onlookers applaud. A cheese-lover at the party offers you a job as a judge at the county fair.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "college_cheese_society_treasurer"}]},
                    "success": "You cut it with a treasurer's eye, to the penny. The man in corduroy salutes the Cheddar Appreciation Society.",
                    "failure": "A former cheese treasurer, and you cut it in three. Somewhere, Gary feels that something is wrong.",
                },
            ],
        },
        {
            "label": "Distract the stranger and take it",
            "description": "Point at the ceiling. Say 'look, a moth'.",
            "critical_failure": "There really is a moth, and it lands in the brie. The stranger takes a long look at you and walks off with the cheese board.",
            "failure": "The stranger doesn't fall for it and gives you a look of weary pity. Everyone nearby saw.",
            "mild_failure": "The stranger glances at the ceiling, then back, then at your hand. You both pretend nothing happened.",
            "mild_success": "The trick works. The stranger looks up, you take the brie. A quiet pang of guilt, and a very good cracker.",
            "success": "The stranger actually sees the moth and cheerfully chases it around the room. You eat in peace.",
            "critical_success": "The stranger sees the moth, names it Maurice and spends the evening adopting him. You get the brie and a very good story.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
        },
    ],
}
