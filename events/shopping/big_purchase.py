# Burning a Hole

EVENT = {
    "id": "shop_big_purchase",
    # A shop shelf: never the day's event, its options are sold by /shop.
    "shop": True,
    "title": "Burning a Hole",
    "description": (
        "There is money in your account and it has started making noises. "
        "Every advert seems to be speaking to you personally.\n\n"
        "Big purchases are calling your name. Your bank balance is "
        "hiding behind the sofa."
    ),
    "options": [
        {
            "label": "Buy a second-hand car",
            "description": "One careful owner. Allegedly.",
            "critical_success": "You haggle so well the dealer throws in a full tank, new tyres and a tearful handshake. The car purrs. You now own a bargain on wheels.",
            "success": "The car is clean, reliable and only smells faintly of someone else's crisps. It's yours, and it starts every time.",
            "mild_success": "The car runs beautifully, but the radio is stuck on a station that only plays brass bands. It's yours now, tubas and all.",
            "mild_failure": "The car is yours, but the passenger door only opens from the outside. Your friends now enter through the boot.",
            "failure": "You drive your new car home and discover it's a lovely shade of beige you didn't choose. It also only reverses with enthusiasm. Still, it's yours.",
            "critical_failure": "The car's previous owner was a clown. The horn honks a tune, the boot is full of tiny bicycles and the receipt is non-refundable. It's all yours.",
            "conditions": {"flags": ["-item_car"], "experiences": ["driving"]},
            "checks": {"money": 1},
            "effects": {"money": "-XL", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["item_car"]},
            "failure_sets": {"flags": ["item_car"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "behind_the_wheel", "option": "teach_yourself_in_a_car_park"}
                        ]
                    },
                    "success": "The car is clean, reliable and smells faintly of crisps. You take it round a supermarket car park first, for old times.",
                    "mild_success": "It's yours. The salesman asks who taught you to park like that. You say 'me'.",
                }
            ],
        },
        {
            "label": "Buy a garden hot tub",
            "description": "Bubbles, but outdoors and expensive.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_fixer_singing_boiler",
                                "outcome": "win",
                                "option": "keep_the_singing",
                            },
                        ],
                    },
                    "success": "It fills perfectly, piped from a boiler that serenades it. You sit in the rain being sung at, feeling smug.",
                },
            ],
            "critical_success": "You catch the end-of-season sale and the installer stays to fit mood lighting for free. Your garden hot tub is a small, steaming paradise.",
            "success": "The hot tub arrives on time, fills perfectly and bubbles like a happy soup. You sit in it in the rain, feeling smug.",
            "mild_success": "The hot tub is lovely, but the bubbles only work on one side. You and your guests take turns on the good half.",
            "mild_failure": "Your new hot tub takes three days to heat up. You sit in it in a coat, waiting, but it is definitely yours.",
            "failure": "The hot tub arrives with a neighbour's cat already living in it. The cat refuses to leave. You now share a hot tub with a cat.",
            "critical_failure": "Your hot tub arrives full of frogs, who have formed a choir. They sing all night. The hot tub is yours. So, legally, are the frogs.",
            "conditions": {"flags": ["-item_hot_tub"]},
            "checks": {"money": 1, "stress": -1},
            "effects": {"money": "-XL", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["item_hot_tub"]},
            "failure_sets": {"flags": ["item_hot_tub"]},
        },
        {
            "label": "Build a gaming PC",
            "description": "For work. Mostly for work.",
            "critical_success": "You spot a mislabelled graphics card at half price and build a machine that could run a small country. The PC is yours and it glows like a disco.",
            "success": "You pick every part wisely and the gaming PC boots first time. It hums quietly and makes you feel like a genius.",
            "mild_success": "Your new PC is brilliant, but you put a fan in backwards. It works, while gently blowing your hair into a quiff.",
            "mild_failure": "The PC is yours, but the lights are stuck on rainbow mode. Your bedroom looks like a nightclub for one.",
            "failure": "You build the PC with one screw left over. It runs, mostly, and sounds like a hairdryer having a crisis. You own it anyway.",
            "critical_failure": "You order the parts but the case arrives in the wrong size, so your gaming PC lives inside an old fish tank. It's yours. The fish are unimpressed.",
            "conditions": {"flags": ["-item_gaming_pc"]},
            "checks": {"intelligence": 1},
            "effects": {"money": "-L", "happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["item_gaming_pc"]},
            "failure_sets": {"flags": ["item_gaming_pc"]},
        },
        {
            "label": "Buy the Phoenix Amulet from the curiosity shop",
            "description": "A gold bird wrapped in flames, warm to the touch. The shopkeeper says it 'stops you dying, once'. No refunds.",
            "critical_success": "The shopkeeper throws in a velvet bag and a wink. The amulet is warm in your hand, like it's alive. You feel very hard to kill.",
            "success": "You hand over a frightening amount of money and the amulet is yours. It hums faintly when you hold it.",
            "mild_success": "It's yours, though the shopkeeper won't stop whispering 'use it wisely'. The amulet hums.",
            "mild_failure": "You pay, and the amulet is yours, but you're sure you saw the shopkeeper's reflection wave goodbye.",
            "failure": "You pay too much and drop it on the way out. It's not even scratched. It's yours. It's watching you.",
            "critical_failure": "The shopkeeper takes the money, hands you the amulet and vanishes, along with the shop. You own it. You can't find the street again.",
            # Only shown to the rich, so it's a big decision, not a default buy.
            "conditions": {"flags": ["-item_phoenix_amulet"], "money": {"min": 300}},
            "checks": {"money": 1},
            "effects": {"money": "-XXL", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["item_phoenix_amulet"]},
            "failure_sets": {"flags": ["item_phoenix_amulet"]},
        },
    ],
}
