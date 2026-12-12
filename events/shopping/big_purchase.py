# Burning a Hole

EVENT = {
    "id": "shop_big_purchase",
    "conditions": {"money": {"min": 150}},
    "weight": 0.6,
    "title": "Burning a Hole",
    "description": (
        "There is money in your account and it has started making noises. "
        "Every advert seems to be speaking to you personally.\n\n"
        "Three big purchases are calling your name. Your bank balance is "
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
            "conditions": {"flags": ["-item_car"]},
            "checks": {"money": 1},
            "effects": {"money": "-XL", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["item_car"]},
            "failure_sets": {"flags": ["item_car"]}
        },
        {
            "label": "Buy a garden hot tub",
            "description": "Bubbles, but outdoors and expensive.",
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
            "failure_sets": {"flags": ["item_hot_tub"]}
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
            "failure_sets": {"flags": ["item_gaming_pc"]}
        },
        {
            "label": "Save the money",
            "description": "Future you sends their thanks.",
            "critical_success": "You close every shopping tab and feel a deep, holy calm. Your savings account sends you a thank-you card.",
            "success": "You walk past all three shops with your head held high. It feels oddly powerful.",
            "mild_success": "You save the money, though you do look at the hot tub brochure every night. Just looking.",
            "mild_failure": "You save the money but spend a week thinking about the car. You know its name. It doesn't know yours.",
            "failure": "You save the money, then lie awake calculating how many hot tubs it would buy. The answer is not soothing.",
            "critical_failure": "You save the money so hard you start reusing teabags. Four times. The fourth cup is just warm sadness.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"}
        },
        {
            "label": "Just window-shop",
            "description": "Looking is free. Mostly.",
            "critical_success": "You spend a glorious day test-driving, test-bathing and test-gaming. The shop staff treat you like royalty and you leave with free biscuits.",
            "success": "You try everything on, sit in everything and press every button. You leave cheerful, empty-handed and unashamed.",
            "mild_success": "Window-shopping is fun until a salesperson starts following you. You lose them behind a display of patio heaters.",
            "mild_failure": "You sit in a showroom hot tub fully clothed. Nobody told you it was full. You squelch home.",
            "failure": "A car salesperson talks at you for two hours. You learn everything about suspension and nothing about how to leave.",
            "critical_failure": "You set off three shop alarms, get stuck in a display car and are photographed for the local paper. The headline says 'Browser'.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"}
        }
    ]
}
