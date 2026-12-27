# Walking across the frozen pond in the park. Is the ice thick enough?

EVENT = {
    "id": "dare_frozen_pond",
    "title": "The Ice Is Probably Fine",
    "description": (
        "It's been cold for a week and the park pond has frozen over. It looks solid. It "
        "sounds solid. There's a duck standing in the middle of it looking smug. The dare is "
        "to walk to the duck and back.\n\n"
        "The ice makes a small noise, like someone clearing their throat."
    ),
    "stages": ["teen", "young_adult", "adult"],
    "options": [
        {
            "label": "Walk to the duck",
            "description": "Slowly. Lightly. Think thin thoughts.",
            "critical_success": "You reach the duck, high-five its wing and glide back. The duck follows you home, impressed.",
            "success": "You make it to the duck and back. The ice groans but holds. What a rush.",
            "mild_success": "You make it, with one foot through a crack on the way back. Cold, but fine.",
            "mild_failure": "The ice cracks and you go in up to your knees. Very, very cold.",
            "failure": "The ice gives way. You're under for a horrible second before you claw your way out.",
            "critical_failure": "The duck flies off. It knew.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Walked out to a smug duck on thin ice",
            "sets": {"personality": {"daring": "+1"}},
            "failure_sets": {"personality": {"daring": "-1"}},
        },
        {
            "label": "Slide across on your belly",
            "description": "Spread your weight like a penguin.",
            "critical_success": "You whizz across like a curling stone and spin to a stop right by the duck. Applause from the whole park.",
            "success": "You slide over and back, laughing all the way. Brilliant fun.",
            "mild_success": "You get halfway and stop. You slide back, very slowly, very cold.",
            "mild_failure": "You crack through on the way back and soak your front.",
            "failure": "You crash through into freezing water and need hauling out with a branch.",
            "critical_failure": "You slide all the way to the deep end, and the ice is thinnest there.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Penguin-slid into the deep end of the park pond",
        },
        {
            "label": "Throw a stone to test it",
            "description": "Science first.",
            "critical_success": "The stone bounces across with a beautiful 'pyoing' noise. Everyone's so entertained they forget the dare.",
            "success": "The stone goes straight through. Dare cancelled. Science wins.",
            "mild_success": "The stone sits there. You still don't go. Wise.",
            "mild_failure": "You hit the duck. The duck is not pleased.",
            "failure": "The stone bounces back and hits you in the face.",
            "critical_failure": "The duck comes for you, across the ice, with intent.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "intelligence": "+XS"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Go for a hot chocolate instead",
            "description": "There's a café by the gates.",
            "critical_success": "The café has a two-for-one deal and you meet someone lovely in the queue.",
            "success": "A lovely hot chocolate. Warmer than a pond.",
            "mild_success": "A lukewarm hot chocolate. Still better than drowning.",
            "mild_failure": "Your mates call you soft. Your hot chocolate is also soft.",
            "failure": "You slip on the icy path to the café.",
            "critical_failure": "You slip on the path and slide all the way onto the pond.",
            "text_variants": [
                {
                    "conditions": {"flags": ["was_frog"]},
                    "success": "Having once been a frog, you know what's under that ice. A lovely hot chocolate, well away from it.",
                    "critical_success": "The café owner hears about your frog days and gives you extra marshmallows out of sympathy.",
                    "failure": "You slip on the icy path to the café and, out of old habit, try to hop.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_frogs_in_wellies",
                                "outcome": "big_loss",
                            },
                        ],
                    },
                    "success": "A lovely hot chocolate. Somewhere under that ice are frogs who remember you, and you're not going near them.",
                },
            ],
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Warm a path across with the forever-warm pebble",
            "description": "Glorp's gift is always warm. It might make the ice a little safer. Or a little thinner.",
            "conditions": {"flags": ["forever_warm_pebble"]},
            "difficulty": "easy",
            "critical_success": "The pebble warms the ice just enough to make it grippy, and not enough to crack it. You walk to the duck like a king, and the duck, for once, is impressed.",
            "success": "The pebble warms a path across, and the ice holds. You reach the duck, with only a small, wet toe.",
            "mild_success": "The pebble makes the ice a bit softer, which helps, and a bit thinner, which doesn't. You get across, but you're not going back that way.",
            "mild_failure": "The pebble warms the ice, and a very small crack runs through it. You stop, and think, and go back.",
            "failure": "The pebble warms the ice, and you step in a shallow, cold puddle. It's not deep, but it's very cold.",
            "critical_failure": "The pebble melts a perfectly round hole in the ice. You and the duck stare at it. The duck has a view.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
    ],
}
