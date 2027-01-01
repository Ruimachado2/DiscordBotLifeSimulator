# The Edible Wallpaper

EVENT = {
    "id": "invent_edible_wallpaper",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Edible Wallpaper",
    "description": (
        "You have invented wallpaper that tastes of roast dinner. The "
        "prototype is up in your hallway. It is, by every measure, "
        "gravy-coloured and slightly warm.\n\n"
        "Your cousin has already licked a corner and gone quiet in a "
        "very respectful way."
    ),
    "options": [
        {
            "label": "Launch it as a product",
            "description": "Roast dinner, by the roll.",
            "critical_success": "A department store orders ten thousand rolls, and a very serious man calls it 'the future of dinner'.",
            "success": "The first run sells out. People are quietly nibbling their own hallways across the country.",
            "mild_success": "A small batch sells to people who love gravy and don't mind a draught.",
            "mild_failure": "It sells, but returns are high. People turn out to dislike being hungry in their own homes.",
            "failure": "Mice get into the first shipment. A very satisfied rumour spreads at once.",
            "critical_failure": "The first run is delivered to a restaurant by mistake. They put it on the menu as a starter.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Keep it in your own hallway",
            "description": "A private feast. A snack for visitors.",
            "critical_success": "Guests rave about the hallway for years. You are asked to host four Christmases on the strength of it.",
            "success": "A comforting corridor. You nibble a bit every Sunday and it grows back, somehow, a little.",
            "mild_success": "It's lovely for about a week. Then it starts to peel.",
            "mild_failure": "Next door's dog finds it at 3am. The hallway is now a bit open-plan.",
            "failure": "The gravy starts to run in the heat. You mop the walls and sigh.",
            "critical_failure": "It goes off over the weekend. The smell is a full Sunday lunch, long gone.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Pitch a pudding version",
            "description": "Custard-coloured. Trifle texture.",
            "critical_success": "The pudding wallpaper wins an award with a large cheque, and a judge weeps at its sponge. A famous baker calls it 'frankly alarming and perfect'.",
            "success": "A gentle hit with the sweet-toothed. You get a nice cheque and a small, loyal fan base.",
            "mild_success": "The custard layer is too thick. People enjoy it anyway, with spoons.",
            "mild_failure": "The trifle layer slips off the wall in the afternoon, and the sponge is a long time in the carpet.",
            "failure": "Wasps. A lot of wasps. A wasp-themed email chain follows.",
            "critical_failure": "The pudding wallpaper is declared a health hazard by someone who was passing, and who was hungry. The fine is not edible.",
            "checks": {"intelligence": 1},
            "critical_success_effects": {"money": 900},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "money_lost": {"critical_failure": -160},
        },
        {
            "label": "Take it down and paint instead",
            "description": "Magnolia. It's the safe choice.",
            "critical_success": "The magnolia is so smooth that a decorator offers you a job on the spot.",
            "success": "Peaceful, boring, and edible only by someone very determined. A lovely hallway.",
            "mild_success": "You paint it and mostly forget the smell of gravy. Mostly.",
            "mild_failure": "The paint peels and takes a corner of roast dinner with it.",
            "failure": "The gravy bleeds through the magnolia. It looks like a very tasteful stain.",
            "critical_failure": "Under the wallpaper is more wallpaper. It's also edible, and older. You decide not to look further.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
