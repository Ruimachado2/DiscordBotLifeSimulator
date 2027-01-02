# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_money_forgotten_gift_card [money_madness/after_money_forgotten_gift_card.py]: give_it_to_a_friend on a loss (in 2 to 8 days)
#   after_money_forgotten_gift_card_well [money_madness/after_money_forgotten_gift_card_well.py]: give_it_to_a_friend on a win (in 2 to 8 days)
# --- End of story links ---

# The Forgotten Gift Card

EVENT = {
    "id": "money_forgotten_gift_card",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Forgotten Gift Card",
    "description": (
        "Tidying a drawer, you find a gift card for a shop you've never liked, from a birthday you can't place. "
        "It has forty pounds on it. The back says it expires 'soon'. The date is smudged.\n\n"
        "It feels like free money. It also feels like a trap."
    ),
    "options": [
        {
            "label": "Spend it all on something sensible",
            "description": "A kettle. An adult thing.",
            "critical_success": "The shop is having a sale and you leave with a kettle and a toaster, and change. A staff member asks if you're free for a modelling job.",
            "success": "You get a very good kettle for forty pounds and feel responsible and warm every morning.",
            "mild_success": "The kettle is fine. It's not exciting, but it boils, and that's enough to count as a win.",
            "mild_failure": "The card has expired and the shop kindly offers to honour half of it. You get half a kettle's worth of regret.",
            "failure": "The card is declined at the till and you queue for ten minutes while a manager tries it.",
            "critical_failure": "The card turns out to be from a shop that closed in 2011. You are escorted off a different, unrelated shop's premises for trying it.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
        },
        {
            "label": "Buy a ridiculous treat",
            "description": "It was never your money anyway.",
            "critical_success": "You buy a novelty cheese scented candle and it somehow becomes the best-smelling thing in your home. You are glowing.",
            "success": "You buy a huge scented candle, a mug and a tiny cactus, and feel a little bit happy.",
            "mild_success": "The treat is a bit silly, but it makes you smile. You keep it on the shelf, mainly to look at it.",
            "mild_failure": "You pay forty pounds for what is, when you look properly, a plain holder for a dirty spoon. It is a very good one.",
            "failure": "The treat is exactly what the shop assistant said it wasn't: broken. There's no receipt, and no refund.",
            "critical_failure": "You spend the card and an extra twenty pounds of your own on a lava lamp that arrives already leaking. Warm wax is everywhere.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "money": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Sell it online",
            "description": "Cash is cash.",
            "critical_success": "A stranger pays thirty-eight pounds in full, instantly, and sends a thank-you message with a small picture of a cat.",
            "success": "You sell it for thirty pounds. The buyer is pleased, you're pleased, and the drawer is tidier.",
            "mild_success": "You sell it for twenty-five pounds after a polite talk about a missing apostrophe.",
            "mild_failure": "The buyer argues the price down to fifteen and calls you 'mate' eleven times.",
            "failure": "The buyer says the card is empty. You check. The card is empty. It was always empty.",
            "critical_failure": "The buyer pays with a payment that later bounces, and you have lost the card and your faith in strangers.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "stress": "+XS"},
        },
        {
            "label": "Give it to a friend",
            "description": "Someone will love it.",
            "critical_success": "Your friend is so touched they burst into tears and bring you a cake the next day, with candles, for no reason.",
            "success": "Your friend loves it and buys something lovely. They keep thanking you in a way that is almost too kind.",
            "mild_success": "They say thanks, you both know you are passing on a present, and everyone is nice about it.",
            "mild_failure": "Your friend says thank you, then spends five awkward minutes realising it is for the rival of the shop they work in.",
            "failure": "Your friend remembers giving it to you, three years ago. There is a very long silence.",
            "critical_failure": "Your friend is very upset that you passed on a present and tells the whole group chat, with pictures of your messages.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "You give it to {friend}, who buys something for the two of you with it. A good afternoon.",
                    "failure": "{friend} gave you that card. Three years ago. {friend} has not forgotten, even if you have.",
                }
            ],
        },
    ],
}
