# Knocking on Death's Door
# Appears when health is very low. Money buys better care.

EVENT = {
    "id": "deaths_door",
    "conditions": {"health": {"max": 25}},
    "weight": 6,
    "title": "Knocking on Death's Door",
    "description": (
        "You wake up on the kitchen floor with no memory of getting "
        "there. Your legs feel like wet noodles. Your vision has gone "
        "slightly purple. A crow is watching you through the window "
        "and taking notes.\n\n"
        "Your body is filing a formal complaint."
    ),
    "options": [
        {
            "label": "Private clinic",
            "description": "Fluffy robes, real doctors, a terrifying bill.",
            "critical_success": "The best doctors in the country fix you up and send you home with a fluffy robe of your own. The bill comes too, sadly.",
            "success": "Top doctors fix you up in a week. The robes were so fluffy you almost didn't want to leave.",
            "mild_success": "The clinic fixes you, but the meals are so fancy that you're hungry every evening. Tiny portions, enormous bill.",
            "mild_failure": "The clinic patches you up, then sends you home early to make room for a celebrity with a sprained thumb.",
            "failure": "The clinic patches you up, but the doctor spends most of the visit telling you about his yacht.",
            "critical_failure": "The clinic treats you in the wrong wing and you leave feeling better, with a nose job you never asked for.",
            "checks": {"money": 1},
            "difficulty": "easy",
            "effects": {"health": 40, "stress": "-M", "money": "-XL"},
            "failure_effects": {"health": "+XL"},
        },
        {
            "label": "Public hospital",
            "description": "Free, but bring a book. And a sandwich.",
            "critical_success": "You're seen straight away by a nurse who sorts you out, makes you a cup of tea and remembers your name on the way out.",
            "success": "After a nine-hour wait, a brilliant nurse sorts you out in four minutes flat.",
            "mild_success": "You're fixed up, but after a twelve-hour wait you've finished your book, your sandwich and someone else's crossword.",
            "mild_failure": "You're seen after eleven hours, patched up and sent home with a leaflet about a condition you don't have.",
            "failure": "You wait so long that the man next to you grows a full beard. You're seen eventually.",
            "critical_failure": "You wait so long that you're mistaken for staff and spend four hours pushing trolleys. You're seen, eventually.",
            "checks": {"stress": -1},
            "effects": {"health": "+XXL", "stress": "+M"},
            "failure_effects": {"health": "+M", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "deaths_door", "option": "public_hospital"}]
                    },
                    "success": "The same nurse as last time takes one look, says 'you again' and sorts you out in four minutes flat.",
                    "critical_success": "The nurse kept your notes. She spots the real problem at once, and you leave better than you have been in years.",
                    "mild_failure": "The nurse from last time is on holiday. You wait, and wait, and are recognised by the vending machine.",
                }
            ],
        },
        {
            "label": "Grandma's healing soup",
            "description": "It's cured everything since 1952.",
            "critical_success": "One spoonful and you could run a marathon. Grandma bottles the recipe, and the crow leaves, very annoyed.",
            "success": "One spoonful and colour floods back into your face. Grandma says she knew all along.",
            "mild_success": "The soup works, slowly. You feel better, but Grandma makes you finish all six litres.",
            "mild_failure": "The soup helps a little, but it's so salty you spend the next day drinking water by the bucket.",
            "failure": "The soup is mostly garlic. You feel slightly better, and nobody will come near you.",
            "critical_failure": "It turns out to be the original 1952 batch. You feel a tiny bit better and can't taste anything for a month.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"health": "+XL", "happiness": "+S"},
            "failure_effects": {"health": "+S", "happiness": "-XS"},
            "text_variants": [
                {
                    # Older characters make it themselves, from the recipe.
                    "conditions": {"age": {"min": 65}},
                    "critical_success": "You follow her card exactly, even the bit that just says 'more'. One spoonful and you could run a marathon. The crow leaves, very annoyed.",
                    "success": "You make it from Grandma's card, gravy stains and all. One spoonful and colour floods back into your face. She always said she knew.",
                    "mild_success": "The soup works, slowly. You feel better, but her recipe only comes in one size, and it's six litres.",
                    "mild_failure": "Grandma's card says 'salt, plenty'. It helps a little, but you spend the next day drinking water by the bucket.",
                    "failure": "Her handwriting could be 'one clove' or 'one hundred'. You feel slightly better, and nobody will come near you.",
                    "critical_failure": "At the back of the freezer is a tub of the original 1952 batch. You feel a tiny bit better and can't taste anything for a month.",
                },
                {
                    "conditions": {
                        "happened": [{"event": "deaths_door", "option": "grandma_s_healing_soup"}]
                    },
                    "success": "One spoonful and colour floods back. Grandma made a double batch after your last scare. She's been waiting.",
                    "failure": "Grandma has strengthened the recipe since last time. It is now entirely garlic. You feel slightly better, alone.",
                },
            ],
        },
        {
            "label": "Walk it off",
            "description": "It's probably nothing. Probably.",
            "critical_success": "You walk it off so thoroughly that you accidentally finish a half marathon. The crow gives up and flies away for good.",
            "success": "Somehow, against all medical advice, you walk it off. The crow looks disappointed. You feel a bit invincible, which is the worst thing to feel.",
            "mild_success": "You walk it off, slowly, with a lot of sitting on benches. The crow follows you the whole way.",
            "mild_failure": "You make it to the end of the road and have to sit on a wall for an hour. You get home worse, but in one piece.",
            "failure": "You do not walk it off. You walk into a lamp post.",
            "critical_failure": "You walk into a lamp post, a bin and a duck pond, in that order. A jogger fishes you out and you spend the week in bed.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"health": "+L"},
            "failure_effects": {"health": -25},
            "failure_sets": {"personality": {"daring": "-1"}},
            "deadly": "Tried to walk it off. It did not walk off",
            "sets": {"personality": {"daring": "+1"}},
        },
        {
            "label": "Ring {hench}",
            "description": "They're paid to take the blame.",
            "critical_success": "{hench} carries you to the hospital on their back, jumps the queue with a fake clipboard and soon you're perfectly well.",
            "success": "{hench} gets you to a doctor in record time.",
            "mild_success": "{hench} gets you seen, eventually, after practising your signature on the forms.",
            "mild_failure": "{hench} gets lost and you see most of the ring road.",
            "failure": "{hench} brings soup, from the wrong flat.",
            "critical_failure": "{hench} puts you in a wheelbarrow and lets go on the hill.",
            "checks": {
                "health": 1,
            },
            "effects": {
                "health": "+L",
            },
            "failure_effects": {
                "health": "-S",
            },
            "conditions": {
                "flags": [
                    "has_henchperson",
                ],
            },
            "sets": {
                "flags": [
                    "hench_loyalty_up",
                ],
            },
        },
    ],
}
