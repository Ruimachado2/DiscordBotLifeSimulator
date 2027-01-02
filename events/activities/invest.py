# Putting money in and taking it out (engine/investments.py). Costs must match the stakes.

EVENT = {
    "id": "activity_invest",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "activity": True,
    "title": "Money Matters",
    "description": "Your money could be doing something. What it does is anybody's guess.",
    "options": [
        {
            "label": "Open a savings account",
            "description": "Put in 40. Grows slowly, never falls.",
            "critical_success": "Open, with a free calendar and a china piggy that looks proud of you.",
            "success": "Open, with a free calendar.",
            "mild_success": "The account is open. It will grow, very gently.",
            "mild_failure": "The pen is on a short chain. The account is open anyway.",
            "failure": "A long queue and a longer form. The account is open.",
            "critical_failure": "The cashier counts it wrong three times. It's in, eventually.",
            "effects": {
                "money": -40,
            },
            "conditions": {
                "flags": [
                    "-invest_savings",
                ],
            },
            "choice_sets": {
                "flags": [
                    "invest_savings",
                ],
            },
        },
        {
            "label": "Buy shares in the bakery",
            "description": "Put in 40. Rises and falls like dough.",
            "critical_success": "You're a shareholder, and you're invited to name a bun.",
            "success": "A firm handshake and a warm bread roll. You're a shareholder.",
            "mild_success": "You're now a part owner of a very small amount of bread.",
            "mild_failure": "Your share certificate has jam on it.",
            "failure": "The baker takes the money without looking up. You own a share.",
            "critical_failure": "You drop the money in the flour bin. It's counted, all covered in flour, and you own a share.",
            "effects": {
                "money": -40,
            },
            "conditions": {
                "flags": [
                    "-invest_bakery",
                ],
            },
            "choice_sets": {
                "flags": [
                    "invest_bakery",
                ],
            },
        },
        {
            "label": "Back the hamster fund",
            "description": "Put in 40. You could win or lose a lot.",
            "critical_success": "The hamster gives you a sunflower seed as a receipt.",
            "success": "The hamster looks you in the eye and nods.",
            "mild_success": "Your stake is in. The wheel begins to turn.",
            "mild_failure": "The manager says the hamster is 'bullish', a money word for hopeful. He means it bites.",
            "failure": "The hamster sits on your money and won't discuss it.",
            "critical_failure": "The hamster bites the cheque, then accepts it.",
            "effects": {
                "money": -40,
            },
            "conditions": {
                "flags": [
                    "-invest_hamster",
                ],
            },
            "choice_sets": {
                "flags": [
                    "invest_hamster",
                ],
            },
        },
        {
            "label": "Close the savings account",
            "description": "Take out what's in it.",
            "critical_success": "The cashier applauds your patience and hands it over.",
            "success": "Out it comes, with a little extra on top.",
            "mild_success": "You get your money, neatly counted.",
            "mild_failure": "A small form, a smaller pen. You get your money.",
            "failure": "The queue takes all morning. You get your money.",
            "critical_failure": "They make you prove you're you, twice. The money is yours.",
            "effects": {},
            "conditions": {
                "flags": [
                    "invest_savings",
                ],
            },
            "choice_sets": {
                "flags": [
                    "cash_out_savings",
                ],
            },
        },
        {
            "label": "Sell the bakery shares",
            "description": "Take what they're worth today.",
            "critical_success": "Sold, and they name the bun after you anyway.",
            "success": "Sold, with a loaf for the road.",
            "mild_success": "Sold at today's price. No hard feelings.",
            "mild_failure": "Sold. You still have the jammy certificate.",
            "failure": "You're paid, and they look at you as if you've left the family.",
            "critical_failure": "The baker pays you out of the till in small coins. It takes an hour.",
            "effects": {},
            "conditions": {
                "flags": [
                    "invest_bakery",
                ],
            },
            "choice_sets": {
                "flags": [
                    "cash_out_bakery",
                ],
            },
        },
        {
            "label": "Pull out of the hamster fund",
            "description": "Take what it's worth today.",
            "critical_success": "Paid out, and the hamster waves.",
            "success": "Paid in full, and a polite squeak.",
            "mild_success": "You're paid out. The hamster shrugs.",
            "mild_failure": "You're paid out. The wheel squeaks sadly at you.",
            "failure": "The hamster turns its back while the manager counts.",
            "critical_failure": "The hamster hands it over one damp note at a time.",
            "effects": {},
            "conditions": {
                "flags": [
                    "invest_hamster",
                ],
            },
            "choice_sets": {
                "flags": [
                    "cash_out_hamster",
                ],
            },
        },
    ],
}
