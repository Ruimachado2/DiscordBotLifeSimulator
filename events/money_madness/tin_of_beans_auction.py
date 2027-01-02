# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   money_rude_one_calls [money_madness/rude_one_calls.py]: sell_it_to_the_rude_one on a win (in 5 to 12 days)
# --- End of story links ---

# The Rare Tin of Beans

EVENT = {
    "id": "money_rare_tin_of_beans",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Rare Tin of Beans",
    "description": (
        "At the back of your cupboard you find a tin of baked beans with a label from 1987 and a cartoon character you don't know. A man on a website for collectors says lots of people want it and it could be worth hundreds.\n\nSix people have already sent you messages. Two of them are very polite and one is not."
    ),
    "options": [
        {
            "label": "Sell it at auction",
            "key": "list_it_at_auction",
            "description": "Let people bid for it.",
            "critical_success": "People fight to bid, and the tin sells for the price of a very large sofa. The winner sends you a thank-you card with a bean on it.",
            "success": "The tin sells for a solid sum. You celebrate with a toast, and no beans.",
            "mild_success": "It sells for a bit more than a normal tin. A bit.",
            "mild_failure": "Nobody bids until the last second, when a man offers three pounds.",
            "failure": "The advert is removed because of 'suspicious beans'. You get a warning email.",
            "critical_failure": "The tin is declared a fake and you are banned from the website. Somebody posts a picture of you with the words 'Bean Seller'.",
            "checks": {"intelligence": 1, "money": 1},
            "critical_success_effects": {"money": 900},
            "effects": {"money": "+M", "stress": "+XS"},
        },
        {
            "label": "Eat the beans",
            "description": "They're beans. They're for eating.",
            "critical_success": "The beans taste exactly like a perfect memory of being seven. You cry a little and eat the whole thing.",
            "success": "They are surprisingly good, a bit sweet, and they taste like the old days.",
            "mild_success": "They are edible. Barely, but edible.",
            "mild_failure": "The beans are a strange colour and you decide to stop at two forkfuls.",
            "failure": "You feel peculiar for a day. You blame the beans and you are correct.",
            "critical_failure": "The beans were not safe at all. You spend a long evening very close to a bathroom.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "health": "-XS"},
        },
        {
            "label": "Keep it on the mantelpiece",
            "description": "Something to pass down the family now.",
            "critical_success": "Visitors admire the tin and it becomes the centrepiece of every dinner. A friend gives you a velvet cushion to put it on.",
            "success": "It looks lovely on the shelf. You feel like the owner of something precious.",
            "mild_success": "The tin sits there and gently watches you.",
            "mild_failure": "A neighbour's cat gets in, knocks it off the shelf and dents it. The dent is called 'character'.",
            "failure": "A visitor asks why there's a tin of beans on your mantelpiece, and you have no real answer.",
            "critical_failure": "The tin rolls off, down the stairs and out the front door. It is last seen heading for the canal.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Sell it to the rude man",
            "key": "sell_it_to_the_rude_one",
            "conduct": "selfish",
            "description": "He's offering cash and he's very insistent.",
            "critical_success": "The rude man turns out to be extremely rich and extremely rude. He pays double and leaves without a word.",
            "success": "You meet him in a car park, swap tin for cash and go home feeling slightly sinister.",
            "mild_success": "He knocks the price down at the last minute. You take it anyway.",
            "mild_failure": "He pays in a mixture of coins and a voucher for a kebab shop.",
            "failure": "He doesn't turn up. His brother does, and his brother wants it for free.",
            "critical_failure": "The man turns out to be a bean inspector. You are given a verbal warning and a small fine.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "+S", "stress": "+S"},
        },
    ],
}
