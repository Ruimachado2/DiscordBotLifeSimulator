# The Loyalty Card

EVENT = {
    "id": "money_loyalty_card_stamps",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Loyalty Card",
    "description": (
        "Your coffee shop loyalty card has nine stamps out of ten. The tenth gets you a free drink. You have carried that card for two years, and without meaning to, you have made it your whole personality.\n\nToday the coffee maker behind the counter says the offer ends tomorrow. The card is a bit damp and very precious."
    ),
    "options": [
        {
            "label": "Buy one coffee and claim the prize",
            "description": "Just one more stamp.",
            "critical_success": "The free drink is huge, the barista adds a biscuit and the whole shop claps.",
            "success": "You get your free drink. It tastes like victory and slightly burnt milk.",
            "mild_success": "The free drink is a small one, but it is yours, and that is enough.",
            "mild_failure": "The free drink turns out to be only 'any tea' and you hate tea.",
            "failure": "The machine is broken, so you pay for a coffee you cannot even have.",
            "critical_failure": "You pay for the stamp, and the barista tells you the card is for a different shop.",
            "checks": {"money": 1, "happiness": 1},
            "effects": {"happiness": "+S", "money": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "money_loyalty_card_stamps",
                                "option": "buy_one_coffee_and_claim_the_prize",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your second completed card. The barista rings a small bell, and you feel you have a whole second personality.",
                    "failure": "The machine is broken. After how well it went last time, you take this personally.",
                }
            ],
        },
        {
            "label": "Buy ten coffees at once",
            "description": "Fill the card and be done with it.",
            "critical_success": "The barista is so impressed that they stamp the card twice and give you a mug.",
            "success": "You spend a lot and drink a lot, and the hum of caffeine makes it feel like a good idea.",
            "mild_success": "You are very awake, a little poor and strangely proud.",
            "mild_failure": "You buy nine cups in two hours and all of them go cold.",
            "failure": "Your hands shake for the rest of the day and your bank balance is still sore.",
            "critical_failure": "You have had so much coffee that you move all the furniture in the shop around before you notice.",
            "checks": {"health": 1, "money": 1},
            "effects": {"money": "-M", "stress": "+S"},
        },
        {
            "label": "Let the card go",
            "description": "It was only a bit of card.",
            "critical_success": "You feel light, and an old woman at the counter gives you a free scone for 'moving on'.",
            "success": "You bin the card. It is a small freedom, and nobody notices.",
            "mild_success": "You let go, but you do think about it that evening, quite a lot.",
            "mild_failure": "You see another customer redeem a card and feel a little pang.",
            "failure": "You bin the card, then find the shop is still running the scheme for another month.",
            "critical_failure": "You bin it, and the barista fishes it out of the bin to give it back. You cannot say no.",
            "checks": {"happiness": 1, "stress": 1},
            "effects": {"stress": "-S", "happiness": "-S"},
        },
        {
            "label": "Ask for more time",
            "key": "argue_for_a_grace_period",
            "description": "Two years of loyalty must count for something.",
            "critical_success": "The manager is moved, hands you the free drink and a lifetime stamp, and shakes your hand.",
            "success": "The manager agrees to honour it, with a slight tut and a free flapjack.",
            "mild_success": "They give you half a free drink, which seems strangely fair.",
            "mild_failure": "The manager says rules are rules, but says it gently.",
            "failure": "A queue forms behind you and people sigh loudly.",
            "critical_failure": "You are asked to leave, and the loyalty card is kept 'for review'.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "stress": "+S"},
        },
    ],
}
