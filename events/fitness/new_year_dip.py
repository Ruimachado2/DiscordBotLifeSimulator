# The Grey Bobbles' Dawn Dip

EVENT = {
    "id": "fitness_new_year_dip",
    "stages": ["adult", "senior"],
    "season": "winter",
    "title": "The Grey Bobbles' Dawn Dip",
    "description": (
        "The Grey Bobbles are a club of pensioners in bobble hats who swim "
        "in the sea every winter morning at dawn. They've invited you to join.\n\n"
        "The sea is 4 degrees. The Bobbles are already in, chatting about bin collections. One of them is ninety-three."
    ),
    "options": [
        {
            "label": "Swim out to the buoy with them",
            "description": "If a ninety-three-year-old can do it...",
            "critical_success": "You reach the buoy and back, glowing pink and wildly alive. The Bobbles give you an honorary bobble hat. You've never felt younger.",
            "success": "The cold is like being punched by a fridge, then marvellous. You swim to the buoy and back. Invigorated.",
            "mild_success": "You make it halfway before turning back, gasping. The Bobbles cheer anyway.",
            "mild_failure": "You can't feel your legs after twenty metres. A Bobble tows you back by your swimsuit.",
            "failure": "Your body stops working and you float like a cork. The coastguard is called. The Bobbles carry on swimming.",
            "critical_failure": "You go numb and drift halfway to France before a fishing boat nets you. You're defrosted in the harbour café with soup.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+M", "health": "+S", "happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Froze solid mid-smug at the dawn sea swim",
        },
        {
            "label": "Dip in up to your knees",
            "description": "It counts. It definitely counts.",
            "critical_success": "Your knees go in and something in your soul resets. You're calmer than you've been in months.",
            "success": "A brief, screaming paddle and then a big flask of tea. Perfect.",
            "mild_success": "Your feet go purple, but you did it. The Bobbles award you a biscuit.",
            "mild_failure": "A wave goes up to your chest without warning. Your scream frightens a seal.",
            "failure": "You slip on seaweed and go fully under. You come up yelling words that make the Bobbles blush.",
            "critical_failure": "A seagull steals your towel while you're in. You walk home wet in December.",
            "checks": {"health": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Hold the towels and pour the tea",
            "description": "Every great team needs support staff.",
            "critical_success": "The Bobbles say it's the best tea in the club's sixty-year history. You're made Honorary Kettle.",
            "success": "You hand out warm towels and hot tea, and hear some astonishing stories about the war and bin men.",
            "mild_success": "Nice, though one Bobble uses your coat as a towel.",
            "mild_failure": "Your flask is lukewarm. The Bobbles are polite about it in a way that hurts.",
            "failure": "The towels blow into the sea. The Bobbles have to walk back blue and dripping. They don't invite you again.",
            "critical_failure": "You fall asleep in the car. They knock on the window, shivering, for ten minutes.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Stay in bed",
            "description": "Duvet: 30 degrees. Sea: 4. Easy maths.",
            "critical_success": "The best lie-in of your life. Later, the Bobbles send a photo. They look frozen. You feel wise.",
            "success": "A warm, glorious, entirely sensible morning in bed.",
            "mild_success": "Warm, though you feel slightly guilty every time you see a bobble hat.",
            "mild_failure": "The Bobbles knock on your door at dawn to collect you. You pretend you're not in.",
            "failure": "Your heating breaks while you're in bed. It's colder than the sea.",
            "critical_failure": "The Bobbles hold their after-swim breakfast in your front garden, very loudly, to make a point.",
            "effects": {"stress": "-S", "health": "+XS"},
        },
    ],
}
