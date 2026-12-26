# The Costume
# Every hero needs a costume. Yours is being made by a pensioner.

EVENT = {
    "id": "spider_costume_nan",
    "conditions": {"flags": ["spider_powers"]},
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Costume",
    "description": (
        "Your nan has found out about your powers. She's not shocked. She "
        "says your granddad could climb walls too, 'after a few sherries'.\n\n"
        "She's got her knitting needles out and a very determined look. "
        "'Every hero needs a costume, pet. What colour?'"
    ),
    "options": [
        {
            "label": "Let nan knit the costume",
            "description": "It's made with love. And a lot of wool.",
            "critical_success": "Nan's costume is warm, stretchy and fabulous. The papers call you 'the Woolly Wonder' and children knit their own. You keep the costume for ever.",
            "success": "A lovely knitted suit with your initial on the front. It's surprisingly good for crime-fighting.",
            "mild_success": "It fits, mostly. One arm is longer than the other. You swing slightly to the left now.",
            "mild_failure": "It's itchy, baggy and has a bobble on top. A burglar laughs at you on your first patrol.",
            "failure": "The wool catches on a nail during your first patrol. You unravel all the way home.",
            "critical_failure": "The costume shrinks in the rain mid-rescue. You have to be cut out of it by the person you were saving.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-M"},
            "critical_success_sets": {"flags": ["item_nans_costume"]},
        },
        {
            "label": "Buy a fancy costume online",
            "description": "Proper heroes wear something shiny.",
            "critical_success": "The costume arrives early, fits perfectly and makes you look fantastic. Nan grudgingly admits it's nice.",
            "success": "Sleek, shiny and very heroic. You look the part at last.",
            "mild_success": "It's fine, but it squeaks when you move. Sneaking is now a challenge.",
            "mild_failure": "It arrives in a child's size. You wear it anyway. It's very tight.",
            "failure": "The costume is for a cartoon chicken. There are no returns.",
            "critical_failure": "The costume never arrives, but nan's catalogue account gets billed for forty of them. She is not best pleased.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-M", "happiness": "+M"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Fight crime in pyjamas",
            "description": "Costumes are for show-offs.",
            "critical_success": "Your stripy pyjamas become iconic. Criminals tremble at the sight of a dressing gown.",
            "success": "Nobody recognises you in your pyjamas. It's the perfect disguise.",
            "mild_success": "It works, but worried neighbours keep walking you home because they think you're sleepwalking.",
            "mild_failure": "A burglar mistakes you for another burglar and asks for help with a window.",
            "failure": "You're picked up for wandering about in pyjamas at night. Nan has to come and collect you.",
            "critical_failure": "Your pyjama bottoms fall down mid-rescue. It's on the front page. Nan has framed it.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "spider_hero",
                                "option": "become_a_masked_vigilante",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The local news has spent weeks on the masked hero. Nobody dreams it's the person in those pyjamas. Perfect disguise.",
                    "failure": "With the whole town hunting for the masked hero, the police are very alert. Nan has to come and collect you.",
                }
            ],
        },
        {
            "label": "Tell nan you've retired",
            "description": "Just to stop the knitting.",
            "critical_success": "Nan is relieved and knits you a jumper instead. It's the nicest jumper you've ever owned.",
            "success": "Nan puts the needles away and makes you a cup of tea. Peace at last.",
            "mild_success": "Nan believes you, but keeps knitting 'just in case'. There's a box of costumes under her bed.",
            "mild_failure": "Nan doesn't believe you. She's knitting a cape now. A long one.",
            "failure": "Nan is so disappointed she tells the whole bingo hall you've 'given up'.",
            "critical_failure": "Nan takes up crime-fighting herself, in the costume she knitted for you. She's better at it than you.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}
