# Mutiny on the Golden Years

EVENT = {
    "id": "travel_pensioner_cruise",
    "title": "Mutiny on the Golden Years",
    "description": (
        "Your bargain cruise is going well until a gang of pensioners, "
        "led by an 87-year-old called Big Margaret, takes control of the "
        "ship with knitting needles and a strongly worded letter.\n\n"
        "The captain has been locked in the sauna. The new course is "
        "'somewhere with a decent buffet'."
    ),
    "options": [
        {
            "label": "Join the mutiny",
            "description": "If you can't beat them, play bingo with them.",
            "success": "Big Margaret names you First Mate. You run the bingo with an iron fist and win a tin of shortbread and the crew's eternal respect.",
            "failure": "You fail the initiation: completing a crossword in pen in under four minutes. You are sentenced to deck quoits until sunset.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+L", "happiness": "+M"}
        },
        {
            "label": "Lead a counter-mutiny",
            "description": "Rally the younger passengers. All three of them.",
            "success": "You retake the bridge with a daring conga line. The captain emerges from the sauna, pink and grateful, and gives you a medal.",
            "failure": "The pensioners see you coming from a mile away. They have been doing this since before you were born. You are tied up with a very nice scarf.",
            "checks": {"health": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "money": "+S", "stress": "+S"},
            "failure_effects": {"health": "-L", "happiness": "-S"}
        },
        {
            "label": "Negotiate peace",
            "description": "Everyone has a price. Theirs is probably biscuits.",
            "success": "You broker the Treaty of the Lido Deck: unlimited custard creams in exchange for steering rights. Peace reigns.",
            "failure": "You offer digestives. A gasp ripples through the crowd. You have insulted them deeply and are made to walk the (very short, very safe) plank into the pool.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "stress": "-M", "social": "+S"}
        },
        {
            "label": "Hide in the sauna",
            "description": "The captain seems to have the right idea.",
            "success": "You and the captain bond over sweaty small talk. By the time the ship docks you are best friends and extremely well moisturised.",
            "failure": "The pensioners turn the sauna up 'to keep the hostages docile'. You emerge three days later the texture of a raisin.",
            "checks": {"health": 1},
            "effects": {"stress": "-L", "health": "+S"}
        }
    ]
}
