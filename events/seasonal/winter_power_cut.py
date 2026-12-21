# The Power Cut

EVENT = {
    "id": "season_winter_power_cut",
    "season": "winter",
    "weight": 2,
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Power Cut",
    "description": (
        "The lights have gone out across the whole street. It is dark, cold and eerily quiet, and the only light comes from a neighbour's torch pointing up at their own chin.\n\n"
        "Your phone is at nine per cent. Your dignity is lower."
    ),
    "options": [
        {
            "label": "Light every candle you own",
            "description": "Instant romance. Mostly.",
            "critical_success": "Forty candles, a cup of cocoa and a blanket. It is the cosiest evening you have had in years.",
            "success": "The living room glows and you sit in it, wrapped up, feeling oddly rich.",
            "mild_success": "It is lovely, though two candles smell of 'Ocean Breeze' and one of 'Christmas Pudding'. They fight.",
            "mild_failure": "The candles are not enough. You find another in the drawer. It is a birthday one.",
            "failure": "You knock one over and spend an hour looking for the wax. You find it in the sofa.",
            "critical_failure": "A candle sets fire to a tea towel. You put it out, but it is a smoky, sooty, damp evening and you have no light.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Go and chat to the neighbours",
            "description": "Strangers become friends in the dark.",
            "critical_success": "The street gathers on the pavement with flasks and folding chairs. It becomes the best party the road has ever had.",
            "success": "You swap stories by torchlight. You learn more about number 12 than you ever wanted to.",
            "mild_success": "A pleasant chat with a neighbour whose name you now actually know.",
            "mild_failure": "You can't see who you are talking to. You tell a long, private story to a wheelie bin.",
            "failure": "The neighbour at number nine takes the chance to tell you every complaint they have saved up.",
            "critical_failure": "You step into a hedge in the dark and are rescued by three people with torches. It is a lot of attention.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Play a board game by torchlight",
            "description": "Whatever is in the cupboard.",
            "critical_success": "It is a game of Monopoly that lasts four hours. You win, and nobody argues, which is a Christmas miracle in January.",
            "success": "A game of Scrabble with a very bright torch. Everyone cheats a little. Everyone is happy.",
            "mild_success": "A game is played. There are missing pieces, and everybody pretends the dice is a bean.",
            "mild_failure": "The torch dies halfway through and so does the game. You agree you were winning.",
            "failure": "A row starts over whether a made-up word counts. The power comes back mid-argument and nobody notices.",
            "critical_failure": "The only game you can find is a jigsaw with a missing sky. You are doing it in the dark.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Go to bed at six",
            "description": "The dark is a sign.",
            "critical_success": "You sleep for eleven blissful hours and wake up as a new person. The lights come on at breakfast.",
            "success": "You wrap up warm and sleep like a log. The power returns to a happy, rested you.",
            "mild_success": "You sleep a bit, then wake at midnight to every light in the house blazing.",
            "mild_failure": "Too cold to sleep. You lie there imagining your own toes.",
            "failure": "You oversleep, miss everything the next morning and the heating is still off.",
            "critical_failure": "You wake up at three, convinced it is morning, and get dressed. It takes a long time in the dark. It is three.",
            "checks": {"health": 1},
            "effects": {"stress": "-M", "health": "+S"},
        },
    ],
}
