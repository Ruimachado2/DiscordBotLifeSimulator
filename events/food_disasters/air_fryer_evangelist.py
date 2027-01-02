# The Air Fryer Evangelist

EVENT = {
    "id": "food_air_fryer_evangelist",
    "conditions": {"flags": ["has_job"]},
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Air Fryer Fan",
    "description": (
        "Someone at work has bought an air fryer, and has found a new "
        "purpose in life. Today they've brought you a plate of air-fried "
        "boiled eggs, air-fried yoghurt and a single air-fried grape.\n\n"
        "'You just have to try it,' they say, eyes shining. 'It changes "
        "everything.' The grape is steaming gently."
    ),
    "options": [
        {
            "label": "Try the grape",
            "description": "Be brave. Be kind.",
            "critical_success": "The grape is somehow brilliant, like a tiny warm raisin pudding. You both agree it's the future of fruit.",
            "success": "Surprisingly good. Sweet, hot and slightly wrinkly. You compliment the chef.",
            "mild_success": "It's fine. A bit like a sad raisin. You smile and say 'mm'.",
            "mild_failure": "It bursts in your mouth, hot as lava. You say 'delicious' through tears.",
            "failure": "The grape is not good. You eat it anyway, and are then handed three more.",
            "critical_failure": "The grape pops in your face and burns your lip. You are given a second grape, 'for balance'.",
            "checks": {"health": 1, "social": 1},
            "effects": {"social": "+M", "health": "-XS"},
        },
        {
            "label": "Ask for the recipe for chips",
            "description": "Steer them to safe ground.",
            "critical_success": "Their chips are golden perfection and they give you the recipe. You have a new best friend and a new favourite tea.",
            "success": "A good chip recipe. They write it on a napkin, glowing with pride.",
            "mild_success": "The chips are okay. The advice is long. You nod for a quarter of an hour.",
            "mild_failure": "They start with chips and drift to air-fried ice cream. You lose the thread.",
            "failure": "You try the recipe at home. The chips are rubbery and the kitchen smells of hot plastic.",
            "critical_failure": "The chips catch fire, politely. The fryer survives, but the fire brigade comes anyway.",
            "critical_success_sets": {"flags": ["best_friend"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "Their chips are golden perfection and they give you the recipe. You have a new favourite tea, and you save a plate for {friend}.",
                }
            ],
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Buy an air fryer to join in",
            "description": "If you can't beat them, join the air fryer fan club.",
            "critical_success": "Your first air-fried dinner is the best you've had all year. You are, for a moment, a believer.",
            "success": "The fryer is great. Your pizza is crisp, the toast is crisp and you feel oddly smug.",
            "mild_success": "It works fine. It also takes up half the worktop. You wonder where the toaster went.",
            "mild_failure": "The manual is 200 pages long. The first dinner is a dry chicken.",
            "failure": "The fryer smells of burnt plastic for a week. You air-fry a sock to check. It's a sock.",
            "critical_failure": "You air-fry a boiled egg. It explodes spectacularly, and the ceiling now has a new feature.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"money": "-M", "happiness": "+M"},
        },
        {
            "label": "Say you're allergic to air",
            "description": "Bold. Possibly too bold.",
            "critical_success": "They are so moved by your 'condition' that they bring you a hot soup instead. You do not correct them.",
            "success": "They pause, nod and put the plate away. You escape with only a small lie on your conscience.",
            "mild_success": "They don't quite believe you, but they let it go. You get a plain biscuit.",
            "mild_failure": "They ask, 'What about the fryer's air?' You have no answer.",
            "failure": "They tell everyone you're allergic to air. People start looking at you with concern.",
            "critical_failure": "HR has a 'quiet chat'. You are now on the office allergies list, under 'Air'.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "-S"},
        },
    ],
}
