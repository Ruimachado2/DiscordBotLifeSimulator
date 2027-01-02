# Split the Bill

EVENT = {
    "id": "money_split_the_bill",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Split the Bill",
    "description": (
        "The dinner is over, the plates are cleared and a friend called Marguerite has produced a calculator. She has highlighted every single item.\n\n"
        "'You had the olives,' she says, 'and the second bread basket. I did not have the second bread basket.'"
    ),
    "options": [
        {
            "label": "Argue about the bread",
            "key": "argue_the_bread",
            "description": "The bread was for everybody. Sharing it is part of dinner.",
            "critical_success": "Your speech about sharing bread is so moving that Marguerite pays for the whole table and thanks you for helping her see it that way.",
            "success": "You win the bread debate and the bill is split evenly. Marguerite says she will 'let it go' for now.",
            "mild_success": "Everyone votes about the bread and it is a tie. You pay a bit less, and so does everyone else.",
            "mild_failure": "The bread is split by weight, and a waiter has to fetch the scales. It takes twenty minutes.",
            "failure": "You lose the argument, pay the full bread and are told the olives were also 'extra'.",
            "critical_failure": "The bread argument gets worse and the restaurant asks you to leave. You are charged for the basket on your way out.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "social": "+S"},
        },
        {
            "label": "Pay the lot and be done",
            "text_variants": [
                {
                    "conditions": {"flags": ["heist_pulled_off"]},
                    "success": "You pay the whole bill from the marrow money. Nobody asks where it came from. Marguerite almost does.",
                    "failure": "You pay the lot with suspiciously crisp notes and Marguerite highlights the serial numbers.",
                }
            ],
            "description": "Peace is worth more than a pound or two.",
            "critical_success": "Your generosity is noticed. A friend slips you the money in secret later, and Marguerite sends a card with an apology and a cheque.",
            "success": "You proudly pay the whole bill. Everyone is delighted, and you get a lot of hugs and some unclear promises.",
            "mild_success": "You pay the lot and somebody promises to pay you back. They seem to really mean it.",
            "mild_failure": "You pay the lot, then notice you paid for a dessert nobody ate. A waiter is sympathetic.",
            "failure": "You pay the lot and no one mentions it again. Marguerite orders a second pudding on your way out.",
            "critical_failure": "You pay the lot, tip generously, then realise the card machine charged you twice. The refund will take six to eight weeks.",
            "checks": {"money": 1},
            "effects": {"social": "+M", "stress": "-S", "money": "-S"},
            "money_lost": {"critical_failure": "-S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Pay for your own and not a penny more",
            "description": "You had a soup. You will pay for the soup.",
            "critical_success": "The waiter says yours is the first honest bill in a year and gives you a small free mint. Marguerite pays your part for a laugh.",
            "success": "You pay precisely for the soup and leave a small, fair tip. It all feels clean and lovely.",
            "mild_success": "Your soup is counted, plus half of the bread, as a compromise. You can live with it.",
            "mild_failure": "The waiter adds the whole table's service fee to your soup. It is a very expensive soup.",
            "failure": "Your soup is somehow more than the steak. You pay, with an air of confusion.",
            "critical_failure": "The till rounds your soup up to an unreasonable amount. You are given a lecture on 'rounding' by management.",
            "checks": {"intelligence": 1},
            "money_lost": {
                "critical_failure": "-S",
                "failure": "-S",
                "mild_failure": "-XS",
                "mild_success": "-XS",
                "success": "-XS",
            },
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Go to the loo and never return",
            "description": "A classic. Rarely a good one.",
            "critical_success": "You slip out of a side door and find a tenner on the pavement. By the time you get home Marguerite has already paid.",
            "success": "You hide for ten minutes, and the bill gets settled without you. Marguerite never raises it.",
            "mild_success": "You hide in the toilet until the bill is paid. Everyone politely pretends not to know.",
            "mild_failure": "You are spotted climbing out of the window. Marguerite is eating a pudding and looks disappointed.",
            "failure": "The door is locked from outside. You are found by the cleaner an hour later, and the bill is waiting.",
            "critical_failure": "You hide so well that the restaurant closes with you inside. The bill grows with an overnight charge you never agreed to.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"money": "+S", "stress": "+XS"},
        },
    ],
}
