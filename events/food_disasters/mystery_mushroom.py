# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   food_more_glowing_mushrooms [food_disasters/mushroom_restaurant_returns.py]: sell_it_to_a_fancy_restaurant on a win (in 4 to 12 days)
# --- End of story links ---

# The Glowing Mushroom

EVENT = {
    "id": "food_mystery_mushroom",
    "weight": 0.5,
    "title": "The Glowing Mushroom",
    "description": (
        "On a walk through the woods you find a mushroom the size of a "
        "football. It is glowing a soft, friendly purple. It hums.\n\n"
        "A squirrel nearby is watching you very closely, as if it has "
        "seen how this goes before."
    ),
    "options": [
        {
            "label": "Eat the whole thing",
            "description": "When in doubt, snack.",
            "critical_success": (
                "The mushroom tastes like thunder. Your brain lights up like "
                "a city at night. You understand maths, birds, tax law and "
                "the squirrel. You are, briefly and permanently, a genius."
            ),
            "success": (
                "It tastes of pepper and lightning. You feel sharper, "
                "happier, and you can suddenly do the crossword in pen."
            ),
            "mild_success": (
                "You feel slightly cleverer and slightly purple. Half the glow, half the genius."
            ),
            "mild_failure": (
                "You hiccup purple bubbles all afternoon. Mildly alarming, mostly embarrassing."
            ),
            "failure": (
                "You glow in the dark for three nights. Your neighbours "
                "complain about the light. The squirrel looks smug."
            ),
            "critical_failure": (
                "The mushroom bites back. You spend a week in hospital, "
                "greener than a pea, while doctors take turns looking at "
                "your tongue. You live, but only just, and you leave the hospital a little different."
            ),
            "checks": {"health": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "standing": {"failure": {"neighbours": "-1"}},
            "critical_success_effects": {"intelligence": "=100"},
            "critical_failure_effects": {"health": "=15"},
            "critical_failure_sets": {"flags": ["mut_random"]},
            "critical_success_sets": {"flags": ["mood_inspired"]},
        },
        {
            "label": "Just give it a little lick",
            "description": "For science. A small amount of science.",
            "critical_success": (
                "One lick and you can understand animals. The squirrel "
                "introduces you to the whole forest. You're the most popular "
                "person in the woods, and possibly the county."
            ),
            "success": (
                "It fizzes on your tongue like sherbet and you feel clever "
                "and cheerful for the rest of the day."
            ),
            "mild_success": ("A pleasant tingle and a sudden urge to hum. Half a buzz."),
            "mild_failure": (
                "Your tongue goes numb and you talk like a cartoon duck until bedtime."
            ),
            "failure": (
                "Your tongue turns purple and stays that way. Everyone "
                "asks if you've been eating crayons."
            ),
            "critical_failure": (
                "One lick and you forget the alphabet. All of it. You spend "
                "a week relearning it from a children's TV show."
            ),
            "checks": {"health": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "critical_success_effects": {"social": 20},
            "critical_failure_effects": {"intelligence": -20},
        },
        {
            "label": "Sell it to a fancy restaurant",
            "description": "A rare wild food. Very expensive.",
            "critical_success": (
                "The head chef gasps, calls it 'the truffle of the gods' and "
                "pays you an outrageous fortune on the spot. Food critics "
                "want your autograph."
            ),
            "success": (
                "The restaurant pays well and names a dish after you. It's a soup. It glows."
            ),
            "mild_success": (
                "The chef pays a fair price but insists on calling you "
                "'Mushroom Person'. Half the fame, half the cash."
            ),
            "mild_failure": (
                "The chef argues the price down to a free starter. You eat it. It's fine."
            ),
            "failure": (
                "The chef laughs you out of the kitchen. You carry the "
                "humming mushroom home on the bus, which is awkward."
            ),
            "critical_failure": (
                "The chef tastes it and floats gently up to the ceiling. The "
                "restaurant is closed, the news blames you and every waiter "
                "in town knows your face."
            ),
            "checks": {"social": 1},
            "effects": {"money": "+M", "social": "+S"},
            "critical_success_effects": {"money": 1500},
            "critical_failure_effects": {"social": -25},
        },
        {
            "label": "Put it back and walk away",
            "text_variants": [
                {
                    "conditions": {"flags": ["demon_haunting"]},
                    "success": "Pib wants to lick it. You march him home by the horns, proud of at least one of you.",
                    "failure": "The squirrel follows you home and stares through the window all evening. Pib lets it in.",
                }
            ],
            "description": "Not everything in the woods is a snack.",
            "critical_success": (
                "You leave the mushroom in peace and the whole forest seems "
                "to thank you. Birds follow you home singing. You feel "
                "absurdly, gloriously happy."
            ),
            "success": ("You walk on, proud of your restraint. The woods are calm and so are you."),
            "mild_success": (
                "You walk away, mostly calm, though you glance back twice. It's still humming."
            ),
            "mild_failure": ("You can't stop thinking about the mushroom. You dream in purple."),
            "failure": (
                "The squirrel follows you home and stares through the window "
                "all evening, clearly disappointed in you."
            ),
            "critical_failure": (
                "The mushroom follows you home. You don't know how. It sits "
                "on the doorstep every night, glowing and humming. It knows "
                "where you live now."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "critical_success_effects": {"happiness": 20},
            "critical_failure_effects": {"stress": 25},
        },
    ],
}
