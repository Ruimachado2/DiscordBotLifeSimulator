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
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
