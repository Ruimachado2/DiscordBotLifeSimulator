# Table for Valentine's

EVENT = {
    "id": "season_valentines_dinner_booking",
    "season": "valentines",
    "weight": 2,
    "stages": ["young_adult", "adult", "senior"],
    "title": "Table for Valentine's",
    "description": (
        "It's Valentine's week and every restaurant in town is booked "
        "solid, apart from one. It's called Le Amour Grill, it has a "
        "violinist, heart-shaped everything and a one-star review that "
        "just says 'why was there a swan'.\n\n"
        "They have exactly one table left on the fourteenth."
    ),
    "options": [
        {
            "label": "Book a romantic table for two",
            "description": "{partner} deserves the swan experience.",
            "conditions": {"partner": ["dating", "married"]},
            "critical_success": "The violinist plays your song, the swan is charming and {partner} gets slightly teary over the heart-shaped lasagne. Easily the most romantic night of the year.",
            "success": "Candles, terrible violin, perfectly decent food. {partner} holds your hand across the table all evening. Love wins.",
            "mild_success": "The food is lukewarm and the violinist plays the same song four times, but {partner} finds it hilarious. Half romantic, half comedy.",
            "mild_failure": "Your table is wedged next to the toilets and the violinist keeps bumping {partner}'s head with the bow.",
            "failure": "The swan takes a dislike to {partner} and chases them round the restaurant. Dessert is cancelled due to swan.",
            "critical_failure": "The violinist proposes to {partner}, the swan eats your starter and the bill has a 'swan surcharge'. The evening ends in a very awkward silence.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "-M", "happiness": "+L", "stress": "-S"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Book it for one. Proudly.",
            "conditions": {"partner": "single"},
            "description": "A table, a candle and nobody to share the chips with.",
            "critical_success": "You dine alone with such style that the whole restaurant applauds. The chef sends out free dessert and the violinist plays you a solo. Iconic.",
            "success": "Best meal of the year. No small talk, no sharing, all the bread. You leave feeling like the main character.",
            "mild_success": "You enjoy the food, though the waiter keeps asking if 'they' are still coming. You stop correcting them and enjoy it anyway.",
            "mild_failure": "The violinist decides you look lonely and plays directly at you, for an hour, while weeping.",
            "failure": "You're seated between two couples who are proposing at the same time. You clap politely through both and eat your soup in shame.",
            "critical_failure": "The restaurant mistakes you for a food critic, then mistakes you for a burglar, and finally lets the swan escort you out.",
            "checks": {"happiness": 1},
            "effects": {"money": "-S", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {"cast": {"ex": "met"}},
                    "success": "{ex} is at the next table, on a bad date. Your meal for one has never tasted better.",
                    "failure": "{ex} is at the next table, proposing to someone, and asks if you'd take the photo.",
                    "critical_failure": "The swan sits you with {ex}, who has also booked for one.",
                }
            ],
        },
        {
            "label": "Host an anti-Valentine's party",
            "description": "Pizza, bad films and everyone who isn't going to Le Amour Grill.",
            "critical_success": "Your party is legendary. Single, coupled, everyone comes, and it gets so good that the restaurant's staff turn up after their shift. Including the swan.",
            "success": "A living room packed with friends, too much pizza and a loud running commentary on a terrible romcom. Much better than violins.",
            "mild_success": "Only a handful of people turn up, but they bring snacks and opinions. A small, cosy rebellion.",
            "mild_failure": "Half the guests leave early for secret dates. You end the night watching the romcom alone, getting quite invested.",
            "failure": "Everyone cancels at the last minute. You eat three pizzas by yourself while the film's couple kiss in the rain.",
            "critical_failure": "Your 'anti-love' party ends with two of your friends getting engaged in your kitchen. Using your ring-shaped onion ring. You are deeply betrayed.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
        },
        {
            "label": "Ignore Valentine's entirely",
            "description": "It's just a Tuesday with extra roses.",
            "critical_success": "You spend the evening doing exactly what you like, then buy all the reduced chocolate the next morning at a fraction of the price. A tactical masterpiece.",
            "success": "A peaceful, ordinary evening. While the world panics about reservations, you have a bath. Bliss.",
            "mild_success": "You mostly manage it, but every advert on TV is someone holding a giant teddy bear. You stay calm. Mostly.",
            "mild_failure": "You can't escape it. Even your toaster has a heart-shaped burn on the bread somehow.",
            "failure": "Your phone fills up with couples' photos. You scroll angrily until midnight and feel worse with every swipe.",
            "critical_failure": "A delivery driver hands you a dozen roses meant for next door, the neighbours see, and by morning the whole street thinks you have a secret admirer who keeps getting the address wrong.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "money_lost": {"critical_success": "-XS"},
        },
        {
            "label": "Cook for one or two in Beach Hut Thirteen",
            "description": "A kettle, a view and no violins.",
            "conditions": {
                "happened": [{"event": "sea_beach_hut", "outcome": "win"}],
                "not_happened": [
                    {"event": "sea_beach_hut", "option": "rent_it_to_strangers", "outcome": "loss"}
                ],
            },
            "critical_success": "Chips, a sunset and a sea like glass. It is the best Valentine's table in the county.",
            "success": "Two striped chairs, a flask and no swan. Lovely.",
            "mild_success": "Chilly, but charming.",
            "mild_failure": "The kettle takes an age.",
            "failure": "The wind takes dinner.",
            "critical_failure": "A swan has found out about the hut.",
            "effects": {"happiness": "+M", "stress": "-S"},
        },
    ],
}
