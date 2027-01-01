# The Heat Level

EVENT = {
    "id": "date_curry_heat_level",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Heat Level",
    "description": (
        "Your date wants to share a curry. At the counter, the waiter asks how "
        "spicy you would like it, on a scale of one to 'ask the chef'.\n\n"
        "Your date says 'medium' very quickly, and glances at you. You have a "
        "sense this is a test, and that you have not been given the syllabus."
    ),
    "options": [
        {
            "label": "Say 'medium' with confidence",
            "description": "Match them. Look chilled.",
            "critical_success": "It is exactly right. You both go back for seconds and agree this is a sign.",
            "success": "A pleasant glow and a good conversation, with only a little sweat.",
            "mild_success": "It's a bit hotter than expected, but you smile through it.",
            "mild_failure": "It is not medium. Whoever decided that was an optimist.",
            "failure": "Your nose runs, your eyes stream and you say 'lovely' in a very high voice.",
            "critical_failure": "You choke so hard on a chilli that the waiter brings a jug of milk and a cushion.",
            "checks": {"health": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-XS", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "ail_dodgy_prawns", "option": "eat_the_lot", "outcome": "win"}
                        ]
                    },
                    "success": "A stomach that saw off that prawn ring barely notices. A pleasant glow and a good conversation.",
                },
            ],
        },
        {
            "label": "Go for the hottest on the menu",
            "description": "Show them who you are.",
            "critical_success": "You finish it without a flinch. Your date is stunned, and so are you.",
            "success": "You sweat through it heroically, and your date slow-claps.",
            "mild_success": "You finish about half, and call that a draw.",
            "mild_failure": "You tap out after four forkfuls, and make a face you will remember.",
            "failure": "You weep openly, and the waiter pats your shoulder.",
            "deadly": "Ordered the hottest curry on the menu to impress a date",
            "critical_failure": "You take one mouthful, turn the colour of the napkin holder and go off like a kettle. The chef comes out, removes his hat and says it has happened only twice before.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": -15, "stress": 15},
            "text_variants": [
                {
                    "conditions": {"experiences": ["travelled"]},
                    "success": "You've eaten hotter things from a cart at a bus station abroad. You barely blink, and your date slow-claps.",
                    "mild_success": "You say it's 'not as hot as the one abroad' twice. It's true, and slightly annoying.",
                    "failure": "You tell your date this is nothing compared to abroad, and then you weep openly into the rice.",
                }
            ],
        },
        {
            "label": "Admit you have a weak tongue",
            "conduct": "honest",
            "description": "Ask for the mildest, and a lot of rice.",
            "critical_success": "Your date admits they hate spice too, and you both order a korma and laugh until the poppadoms arrive.",
            "success": "They are relieved. You share a mild curry and a cheerful moment.",
            "mild_success": "They nod politely, and quietly add a little chilli to their half.",
            "mild_failure": "They look disappointed for a flicker, then recover.",
            "failure": "They tell a long story about a man who ate a Carolina Reaper, and it's clearly aimed at you.",
            "critical_failure": "The waiter announces 'one mild korma for the baby' to the whole restaurant.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Order four dishes and share them all",
            "description": "Heat levels are just a suggestion.",
            "critical_success": "The table groans, everyone loves everything and your date says it's the nicest meal in months.",
            "success": "It is a feast. You each find a favourite, and you split the leftovers.",
            "mild_success": "Too much food, but a lovely mess.",
            "mild_failure": "Two of the dishes arrive nuclear, and the table smells of a battle.",
            "failure": "The bill is longer than the menu, and the conversation is shorter.",
            "critical_failure": "You order a fifth dish by pointing at a stranger's plate, and a stranger is angry.",
            "checks": {"social": 1, "money": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
        },
        {
            "label": "Order like a local",
            "description": "You've been places. Ask for it the way they make it at home.",
            "critical_success": "The waiter's face lights up. The chef comes out, you swap stories, and the table is covered in dishes nobody else is offered.",
            "success": "You order something you learnt abroad. It is perfect, and your date asks to hear about every trip.",
            "mild_success": "The kitchen has run out, but the waiter is touched that you asked.",
            "mild_failure": "You mispronounce it and get a plate of pickles.",
            "failure": "What you ordered turns out to be a type of bus. The waiter is very patient.",
            "critical_failure": "You have insulted the chef's home village. Your curry arrives at 'ask the chef' and he watches you eat it.",
            "conditions": {"experiences": ["travelled"]},
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 15},
        },
    ],
}
