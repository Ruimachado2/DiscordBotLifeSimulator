# The Leftover Coins

EVENT = {
    "id": "travel_leftover_coins",
    "stages": ["young_adult", "adult", "senior"],
    "title": "A Pocketful of Abroad",
    "description": (
        "You are at the airport on the way home with a jar of foreign coins, none of which can be exchanged. There are eleven pounds' worth, in a currency nobody in this country has heard of.\n\n"
        "The shops will not take them. The bureau says 'no coins'. Your flight boards in forty minutes."
    ),
    "options": [
        {
            "label": "Spend it all in the duty-free",
            "description": "Whatever it buys.",
            "critical_success": "The cashier takes every coin, laughing. You leave with a huge bar of chocolate, a tiny teddy and a free tote bag.",
            "success": "The coins buy a good-sized chocolate bar and a bottle of water. A fair swap.",
            "mild_success": "They buy a very small chocolate bar, and you are happy enough.",
            "mild_failure": "The till will not take half of them. You leave with a pen.",
            "failure": "The cashier calls a manager, who calls a supervisor. You miss the first boarding call.",
            "critical_failure": "The coins turn out to be from the wrong country entirely. You leave with nothing and a stern lecture.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "money": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Drop them in the charity box",
            "description": "A good deed, and lighter pockets.",
            "critical_success": "The charity volunteer is thrilled and gives you a sticker. A stranger behind you matches the donation. You glow all the way home.",
            "success": "The coins clink into the box. You feel generous and a little smug.",
            "mild_success": "The box is full, but the volunteer thanks you anyway.",
            "mild_failure": "The box eats half the coins and jams on a euro.",
            "failure": "The volunteer says the charity cannot take foreign coins. You carry them back through security.",
            "critical_failure": "The coins set off the scanner. A guard asks you to explain at length.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-XS"},
        },
        {
            "label": "Keep them for next time",
            "description": "You will be back. Probably.",
            "critical_success": "Next year, you find the jar and the coins buy a feast. It was a good idea, and so far in the future that it feels like a gift.",
            "success": "The jar goes on a shelf. It is a souvenir and a promise.",
            "mild_success": "The jar sits in a drawer, gathering dust but not complaints.",
            "mild_failure": "The jar breaks in your suitcase. The coins are now in your socks.",
            "failure": "The coins are lost at the bottom of the bag and never seen again.",
            "critical_failure": "The coins are confiscated at the gate for being 'suspiciously heavy'. You are not allowed to see them again.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-XS", "failure": "-XS"},
            "effects": {"stress": "-XS", "happiness": "+XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["escaped_galactic_services"]},
                    "success": "The jar goes on the shelf next to your memories of Galactic Services, where nothing had a price and these still wouldn't have covered it.",
                    "failure": "The coins are lost at the bottom of the bag. After Galactic Services, you can't feel too strongly about losing things.",
                }
            ],
        },
        {
            "label": "Try the slot machine",
            "description": "Gambling with Monopoly money.",
            "critical_success": "The slot machine pays out in real money, which you do not understand until the cashier counts it. Go home richer.",
            "success": "A small win. You leave with a handful of the right currency.",
            "mild_success": "You win a free game, which you lose straight away. Fun while it lasted.",
            "mild_failure": "The machine takes the coins and flashes a rude message.",
            "failure": "The machine eats every coin and a plastic token that was not yours.",
            "critical_failure": "The machine jams. A man in a tie asks if you broke it, and you did not, but he is not sure.",
            "checks": {"happiness": 1},
            "difficulty": "hard",
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-XS", "mild_failure": "-XS"},
        },
    ],
}
