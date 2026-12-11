# The Wedding Day

EVENT = {
    "id": "rel_wedding_day",
    "followup_only": True,
    "conditions": {"partner": "married"},
    "title": "The Wedding Day",
    "description": (
        "It's the big day! The venue is booked, the guests are arriving, "
        "and your partner looks wonderful.\n\n"
        "Then the best man reports that a goat has got into the marquee. "
        "Nobody knows whose goat it is. It is eating the cake."
    ),
    "options": [
        {
            "label": "Make the goat a guest",
            "description": "It's here now. Give it a bow tie.",
            "success": "The goat walks down the aisle with the rings. Everybody agrees it's the best wedding they've ever been to.",
            "failure": "The goat eats the rings, the vows and the vicar's notes. You get married anyway, off by heart.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+M"}
        },
        {
            "label": "Buy a new cake in an hour",
            "description": "A race against time and the bakery's closing hours.",
            "success": "You sprint into the bakery as it closes and leave with a five-tier masterpiece. The guests never knew.",
            "failure": "The only cake left is shaped like a dinosaur. It is in all the photos.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"money": "-M", "happiness": "+M", "stress": "+S"}
        },
        {
            "label": "Elope right now",
            "description": "Grab your partner. Leave out the back.",
            "success": "You run off and get married on a beach by a man selling ice cream. It's perfect. The guests eat the rest of the goat's leftovers.",
            "failure": "Your grandmother catches you at the car park. You are marched back inside by the ear.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-S"}
        },
        {
            "label": "Let Grandma handle it",
            "description": "She's dealt with worse.",
            "success": "Grandma has the goat out, the cake repaired and the DJ sorted in ten minutes. She's the real star of the day.",
            "failure": "Grandma handles it by adopting the goat. It's coming on the honeymoon.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+M"}
        }
    ]
}
