# The Worst Ghost in Britain

EVENT = {
    "id": "ghost_bad_haunter",
    "min_age": 16,
    "max_age": 100,
    "title": "The Worst Ghost in Britain",
    "description": (
        "Your home is haunted. You know this because a translucent man "
        "named Gerald keeps floating into the kitchen at 3am and saying "
        "\"boo\" in the tone of someone asking for the Wi-Fi password.\n\n"
        "Tonight he knocked over a single teaspoon, then apologised for "
        "twenty minutes. He says if he doesn't scare someone by Friday, "
        "the Ghost Council will downgrade him to a draught."
    ),
    "options": [
        {
            "label": "Give him haunting lessons",
            "description": "Coach Gerald into a proper menace.",
            "success": "After a week of training, Gerald rattles chains so well the neighbours move out. He thanks you with a spectral fruit basket that tastes faintly of 1874.",
            "failure": "Gerald's big moment arrives. He floats through the wall, trips on nothing, and moans \"wooo\" so politely that the Ghost Council demotes him to a mildly cold patch. He now lives in your sock drawer.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": 8, "social": 6, "stress": -4}
        },
        {
            "label": "Pretend to be terrified",
            "description": "Scream at the teaspoon. Sell it.",
            "success": "You shriek, faint onto the sofa and award yourself an imaginary acting prize. Gerald is promoted to Senior Poltergeist and finally stops visiting at 3am.",
            "failure": "You overact so badly that Gerald realises you're faking. He sulks for a month, which mostly means sighing loudly inside the walls and dimming the lights during your favourite programmes.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": 6, "stress": -8}
        },
        {
            "label": "Charge tourists to see him",
            "description": "Ghost tours, five pounds a head.",
            "success": "\"Gerald's Gentle Haunting Experience\" becomes a hit with families. He signs autographs in fog on the bathroom mirror and you rake it in.",
            "failure": "The first coach party arrives and Gerald gets stage fright, hiding in the airing cupboard all evening. Forty tourists demand refunds and one leaves a review simply reading \"just a cupboard\".",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": 12, "social": 5}
        },
        {
            "label": "Introduce him to a dating app",
            "description": "Maybe he's just lonely.",
            "success": "Gerald matches with a sophisticated Victorian lady ghost from the library. They haunt the park together every Sunday and he's never been happier. Neither have your teaspoons.",
            "failure": "Gerald's profile photo is just a blur, and his first date turns out to be a smoke alarm. He's heartbroken, and now he moans at 3am for emotional reasons.",
            "checks": {"social": 1},
            "effects": {"happiness": 10, "stress": -5}
        }
    ]
}
