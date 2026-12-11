# Too Rich to Function

EVENT = {
    "id": "money_buy_volcano",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"money": {"min": 250}},
    "title": "Too Rich to Function",
    "description": (
        "You have so much money that ordinary purchases no longer bring "
        "you joy. Late one night, a website called LuxuryNonsense.biz "
        "offers you the deal of a lifetime.\n\n"
        "Today's options: a slightly used volcano, a solid-gold hamster "
        "wheel, or a private island shaped exactly like your face."
    ),
    "options": [
        {
            "label": "Buy the volcano",
            "description": "Every villain starts somewhere.",
            "success": (
                "Your volcano is dormant, cosy and has excellent views. You "
                "host barbecues on the rim. Guests rate it 'hot, in every "
                "sense'."
            ),
            "failure": (
                "The volcano was not as dormant as advertised. It erupts "
                "during your housewarming party. The lava destroys your "
                "deckchairs and, more importantly, your dignity."
            ),
            "checks": {"money": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+M", "money": -200},
            "failure_effects": {"health": "-XL"},
            "deadly": "Fell into their own volcano at the housewarming"
        },
        {
            "label": "Solid-gold hamster wheel",
            "description": "For the hamster you don't have yet.",
            "success": (
                "You adopt a hamster called Lord Whiskerton who runs on his "
                "golden wheel with tremendous dignity. He becomes a social "
                "media icon with his own fragrance line."
            ),
            "failure": (
                "The wheel weighs 400 kilos. It rolls out of the delivery "
                "van, down the hill and into the town fountain. The "
                "council sends you an invoice and a very confused hamster."
            ),
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "health": "+M", "money": -120}
        },
        {
            "label": "The face-shaped island",
            "description": "Your face. In the ocean. Forever.",
            "success": (
                "Sailors use your island's nose as a landmark. Tourists pay "
                "to picnic on your eyebrows. Somehow, it turns a profit."
            ),
            "failure": (
                "Erosion slowly gives your island a moustache, then a frown. "
                "A geography textbook now labels it 'Grumpy Isle'. Children "
                "everywhere learn your disappointed expression."
            ),
            "checks": {"money": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M", "money": -250}
        },
        {
            "label": "Give it all to a pigeon charity",
            "description": "Generosity, but make it weird.",
            "success": (
                "The pigeons build you a statue out of breadcrumbs. You feel "
                "warm, fuzzy and oddly respected by birds everywhere."
            ),
            "failure": (
                "The charity was just one pigeon in a tiny hat. He has "
                "spent your donation on more tiny hats. He will not be "
                "taking questions."
            ),
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-L", "social": "+M", "money": -100}
        }
    ]
}
