# Gran's Loyalty Cards

EVENT = {
    "id": "family_gran_loyalty_cards",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Gran's Loyalty Cards",
    "description": (
        "Your gran has seventeen loyalty cards, a handbag full of coupons and a list of shops that 'owe her'. She has asked you to come with her on a 'little shop'.\n\n"
        "There is a strategy. It involves a clipboard."
    ),
    "options": [
        {
            "label": "Be her helper",
            "key": "be_her_wingperson",
            "description": "Gran's plan, your legs.",
            "critical_success": "Gran's strategy is flawless. You walk out with a free trolley of shopping, a cake and a standing ovation from the staff.",
            "success": "Gran's coupons work and the till reads minus fourteen pounds. Everyone is stunned and you get a hug.",
            "mild_success": "You save a bit and learn a lot. Gran is very pleased with herself in the cafe afterwards.",
            "mild_failure": "One coupon expired in 2011. The cashier is kind and Gran is not.",
            "failure": "Gran hands over a coupon for a different shop. The cashier calls the manager and Gran calls her solicitor.",
            "critical_failure": "Gran's coupon is real, but the shop is not. You are in the wrong shop with a clipboard and a stranger's trolley.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "happiness": "+M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["item_alien_loyalty_card"]},
                    "critical_success": "You lend Gran your abduction loyalty card. The till flashes green, a voice says 'valued customer' and she gets a free trolley for life.",
                    "success": "You lend Gran the card the aliens gave you. It works. Gran does not ask why. She asks if there's a second one.",
                    "failure": "Gran tries your abduction card. The till plays a weather report for ships and calls the manager.",
                }
            ],
        },
        {
            "label": "Carry the bags and keep quiet",
            "description": "The safest job.",
            "critical_success": "You carry the bags in dignified silence and Gran gives you a note 'for your trouble' and a biscuit with real jam in it.",
            "success": "You carry the bags. Gran says you're 'a good egg', which is very high praise from her.",
            "mild_success": "You carry the bags, but she has bought forty tins of peaches. You feel it in your arms.",
            "mild_failure": "One bag splits and tins of peaches roll down the aisle like a jolly avalanche.",
            "failure": "You drop an egg box in the car park. Gran says nothing, but her face says a lot.",
            "critical_failure": "A bag handle snaps in the car park. Gran's shopping becomes a slow-motion landslide.",
            "checks": {"fitness": 1},
            "failure_effects": {"health": "-XS"},
            "effects": {"fitness": "+S", "money": "+XS", "happiness": "+S"},
        },
        {
            "label": "Point out she's holding someone else's coupon",
            "conduct": "honest",
            "description": "Honesty. In public.",
            "critical_success": "Gran is touched and returns the coupon to its owner, who is so moved that she gives you both a free jar of jam.",
            "success": "Gran sighs crossly, hands it back and a small cheer goes up. She tells the story for weeks.",
            "mild_success": "Gran grumbles, hands it back and says she was 'keeping it safe'.",
            "mild_failure": "Gran refuses and a mini-argument breaks out. A small crowd gathers.",
            "failure": "Gran takes offence and withholds the biscuit for the whole day.",
            "critical_failure": "Gran is so offended that she takes her tin of peaches, marches off and leaves you on the pavement.",
            "checks": {"social": 1, "stress": -1},
            "failure_effects": {"social": "-S"},
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Take her to the cafe instead",
            "description": "A cup of tea beats a coupon.",
            "critical_success": "Gran tells you stories about the 1960s for three hours. The cafe adds her to its wall of fame. It's a lovely, long afternoon.",
            "success": "Gran enjoys the tea and the teacake, and you learn she once met a man who knew a Beatle.",
            "mild_success": "The tea is fine. The teacake is dry. The company is lovely.",
            "mild_failure": "The cafe is closed, and so is the next one. You end up at a garden centre with tea in a plastic cup.",
            "failure": "The cafe charges Gran for 'extra hot water'. She makes a fuss you'll remember.",
            "critical_failure": "Gran gets chatting to the owner and sells them a quilt. You leave with the bill.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M", "money": "-XS"},
        },
    ],
}
