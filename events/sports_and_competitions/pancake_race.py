# The Pancake Race

EVENT = {
    "id": "sport_pancake_race",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Pancake Race",
    "description": (
        "It is Shrove Tuesday and the high street has been closed off. Forty people in aprons stand on the start line with frying pans.\n\n"
        "The rule is simple: flip at the start, flip at the finish, and do not drop it. The man next to you has been practising since January."
    ),
    "options": [
        {
            "label": "Run flat out",
            "description": "Speed beats technique.",
            "critical_success": "You cross the line first with the pancake still in the pan. The mayor presents you with a lemon on a ribbon.",
            "success": "A fast run and a clean flip. You finish in the top three and your name goes on the chalkboard.",
            "mild_success": "You finish mid-pack with a slightly crumpled pancake. Respectable.",
            "mild_failure": "The pancake lands on the road. You pick it up and carry on, and nobody says a word.",
            "failure": "Your pancake sticks to the ceiling of a bus shelter. You are disqualified for style.",
            "critical_failure": "You slip on someone else's pancake and slide the last ten yards on your front. The photograph is in the local paper.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Jog and flip with care",
            "description": "Slow, steady and edible.",
            "critical_success": "Your gentle jog and perfect flips win the Style Award. It does not exist, but the crowd invents it for you.",
            "success": "You finish with an immaculate pancake and eat it at the end. It is delicious.",
            "mild_success": "You finish near the back, but your pancake is lovely.",
            "mild_failure": "You are so careful that you finish behind a man in a gorilla suit.",
            "failure": "Your pancake sticks to the pan and will not flip. You carry it, folded, like a small tragedy.",
            "critical_failure": "The pancake lands inside your own sleeve. You finish the race with a warm arm.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
        },
        {
            "label": "Bring your own sugar and lemon",
            "description": "Eat the evidence at the finish.",
            "critical_success": "You eat it fresh and hot at the finish line. A stranger offers you theirs as well and you are crowned the Pancake Champion by acclaim.",
            "success": "Lemon, sugar, finish. You are the only one who looks satisfied.",
            "mild_success": "The sugar gets everywhere, but the pancake gets eaten.",
            "mild_failure": "The lemon squirts into your eye halfway down the road.",
            "failure": "You spend so long arranging the toppings that you are overtaken by a pushchair.",
            "critical_failure": "The sugar bag splits at the start line and you are covered in it. Wasps follow you for the whole race.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "social": "+XS", "money": "-XS"},
        },
        {
            "label": "Cheer from the pavement",
            "description": "Hold the coats. Watch the chaos.",
            "critical_success": "You are handed a free pancake from a stall for being the loudest cheerer. The race is won by someone you know.",
            "success": "Cheering is easy and the weather is nice. A lovely afternoon.",
            "mild_success": "You hold a stranger's coat for forty minutes and are not thanked.",
            "mild_failure": "It starts to rain and you have no hat.",
            "failure": "A flying pancake hits you on the shoulder. A child apologises, sticky and unrepentant.",
            "critical_failure": "A pancake lands on your head. The photographer, of course, is looking right at you.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}
