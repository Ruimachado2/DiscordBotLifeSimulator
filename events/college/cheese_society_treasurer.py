# The Cheese Society Treasurer

EVENT = {
    "id": "college_cheese_society_treasurer",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Cheese Society Treasurer",
    "description": (
        "At the freshers' fair you wandered past a stall, nodded at something, "
        "and have now been elected Treasurer of the Cheddar Appreciation "
        "Society. You were not told there was a vote.\n\n"
        "The society's entire funds are a biscuit tin containing nine pounds "
        "forty and a note that says 'DO NOT LET GARY NEAR THE BRIE'."
    ),
    "options": [
        {
            "label": "Run a sponsored cheese roll",
            "description": "Down the hill, after the cheese.",
            "critical_success": "The roll is a sensation. The local paper runs it on page three and the cheese wins by a rind. You raise enough to buy a proper cheese board.",
            "success": "Forty students chase a cheese down the hill and it goes very well. The tin is heavier than it has ever been.",
            "mild_success": "A few people roll, a few more watch. The tin gets a modest bump.",
            "mild_failure": "The cheese is faster than anyone expected and ends up in a duck pond. The ducks are very happy.",
            "failure": "Two people crash into a hedge and the rest refuse to pay. The tin ends up lighter than before.",
            "critical_failure": "You trip halfway down the hill. The cheese, which was behind you, does not stop. The society raises a record sum in your memory.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"money": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "deadly": "Overtaken and flattened by a sponsored cheese",
        },
        {
            "label": "Do the accounts properly",
            "description": "A spreadsheet. With formulas.",
            "critical_success": "Your spreadsheet is so beautiful that the students' union offers you a paid post. You find an extra twenty pounds down the back of the tin.",
            "success": "The books balance. You identify that Gary has been eating the stock, and the society makes a rule about it.",
            "mild_success": "The books almost balance. You are off by a pound and a Babybel.",
            "mild_failure": "You spend all night on the spreadsheet and still can't find the missing eighty pence.",
            "failure": "The spreadsheet crashes and you lose the formula for how much Stilton the society should own.",
            "critical_failure": "You discover the society has been paying for an annual subscription to a Swiss cheese magazine nobody remembers, for nine years. You have to explain it to everyone.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "money": "+XS"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "school_tuck_shop_bank", "outcome": "win"}]
                    },
                    "success": "After the playground bank, a society tin holds no mysteries. The books balance and Gary is found out.",
                }
            ],
        },
        {
            "label": "Hold a tasting evening",
            "description": "Everyone brings something smelly.",
            "critical_success": "The tasting is the social event of the term. Someone brings a cheese from their grandmother's village that makes everyone cry with joy.",
            "success": "A lovely evening of cheese and chat. You make friends with three people and an extremely pungent Roquefort.",
            "mild_success": "It's pleasant. The Edam is a bit sad, but nobody minds.",
            "mild_failure": "Someone brings a Limburger that clears the room. You finish the tasting alone with Gary.",
            "failure": "The smell triggers the fire alarm and the whole hall is evacuated. You are blamed in the minutes.",
            "critical_failure": "The cheese smell is so strong the whole building is shut for two days and the cleaners threaten to quit. You are barred from the building.",
            "checks": {"social": 1, "health": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_cheese_trip",
                                "option": "ask_clive_lots_of_questions",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Everything Clive told you at the factory comes flooding back. You're the toast of the society.",
                },
                {
                    "conditions": {
                        "happened": [{"event": "school_cheese_trip"}],
                        # They never saw Clive or the vat from the coach.
                        "not_happened": [
                            {
                                "event": "school_cheese_trip",
                                "option": "sit_at_the_back_of_the_coach",
                            }
                        ],
                    },
                    "success": "Halfway through, Clive from the school trip walks in, weeps at your Stilton and stays all night. The society has never been so learned.",
                    "mild_success": "You pass off a lot of Clive's curd facts as your own. It goes down well.",
                    "failure": "The smell takes you straight back to the vat on the school trip, and you set off the fire alarm getting out.",
                },
            ],
        },
        {
            "label": "Resign",
            "description": "Hand over the tin and go.",
            "critical_success": "Your resignation is so graceful that everyone applauds. You are named Treasurer Emeritus, which comes with a free cheese scone.",
            "success": "You hand over the tin and go. Gary takes it with a tear in his eye. It is fine.",
            "mild_success": "You resign. Nobody replaces you, so you're asked back twice anyway.",
            "mild_failure": "The society refuses to accept your resignation, citing the constitution, which is a napkin.",
            "failure": "Gary takes your resignation personally and spends a week sending you cheese-related memes.",
            "critical_failure": "The society holds a vote of no confidence on your resignation, and the outcome is that you cannot resign for the rest of term.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
