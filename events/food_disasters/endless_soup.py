# The Soup That Won't Stop

EVENT = {
    "id": "food_endless_soup",
    "title": "The Soup That Won't Stop",
    "description": (
        "You made a big pot of leek and potato soup. That was four days ago. "
        "However much you eat, the pot is always full. This morning it was "
        "fuller. It's now spilling down the hall and next door's cat has "
        "stopped popping round.\n\n"
        "The soup is delicious, which somehow makes it worse."
    ),
    "stages": ["adult", "senior"],
    "options": [
        {
            "label": "Feed the whole street",
            "description": "Soup kitchen. Free bowls. Make friends.",
            "critical_success": "The whole street comes for soup. Then the whole town. You're named Citizen of the Year and the soup finally sighs and stops.",
            "success": "Everyone loves it. You meet neighbours you've never spoken to. The soup slows down a little, flattered.",
            "mild_success": "Some neighbours come round. The soup keeps going, but at least it's appreciated.",
            "mild_failure": "It turns out nobody on the street likes leeks. You end up giving it to the ducks, who now follow you around.",
            "failure": "The soup spills into the street and the council fine you for 'unlicensed leeks'.",
            "critical_failure": "Neighbours come round, the soup engulfs their shoes, and you get a letter from the residents' association.",
            "text_variants": [
                {
                    "conditions": {"rep": {"neighbours": {"min": 3}}},
                    "success": "The street likes you, so they bring their own bowls and a rota. The soup slows down, flattered.",
                    "critical_success": "They declare a soup festival in your honour. The pot takes a bow and stops.",
                    "failure": "Even your friends on the street can't keep up. The council fine you for 'unlicensed leeks'.",
                },
            ],
            "checks": {"social": 1},
            "money_lost": {"failure": "-S"},
            "effects": {"social": "+L", "happiness": "+M"},
            "standing": {"critical_failure": {"neighbours": "-2"}, "failure": {"council": "-1"}},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Find the recipe's flaw",
            "description": "Check the cookbook. There's a reason for this.",
            "critical_success": "You discover the secret: you added one leek too many. You remove it with tweezers and the soup stops at once. You feel like a genius.",
            "success": "You find a note in the cookbook margin: 'NEVER STIR ANTICLOCKWISE'. You stir clockwise. The soup calms down.",
            "mild_success": "You slow the soup down to a polite trickle, which is manageable.",
            "mild_failure": "You read the recipe out loud and the soup doubles. Apparently it likes being talked about.",
            "failure": "The cookbook is in a language you can't read and appears to be sweating.",
            "critical_failure": "You find out the cookbook is a lost grimoire. The soup gains the ability to speak and it's very rude.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "-M"},
        },
        {
            "label": "Eat it all in one sitting",
            "description": "A spoon. A bib. Destiny.",
            "critical_success": "You finish the pot in one heroic go. The soup stops, defeated. You are named Spoon Champion at the county fair.",
            "success": "You eat until the pot is empty. You're very full and very proud. The soup doesn't come back.",
            "mild_success": "You eat most of it and the soup slows down out of respect.",
            "mild_failure": "You're halfway through when the pot refills itself. You lie on the floor, groaning.",
            "failure": "You eat so much you need a lie down for three days. The soup grows while you rest.",
            "critical_failure": "You eat, and eat, and eat. The soup keeps pace. Your family find you surrounded by an ocean of leek.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Lost a staring contest with a bottomless pot of leek and potato soup",
        },
        {
            "label": "Move out and let it have the house",
            "description": "It's a soup house now.",
            "critical_success": "You charge the soup rent. It pays on time, in vouchers, and gets the place smelling lovely. Best lodger anyone's ever had.",
            "success": "You stay with a friend for a week. When you come back, the soup has gone, leaving only a thank-you note.",
            "mild_success": "You stay at a B&B. When you come back, the soup is still there, but it's tidied up.",
            "mild_failure": "The B&B serves you leek and potato soup for breakfast. You scream.",
            "failure": "You come back to find the soup has invited its friends: a tomato and a mushroom.",
            "critical_failure": "The soup changes the locks. Your post now arrives addressed to 'The Soup'.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "money": "-S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Use SoupLord's family ladle",
            "description": "It has seen off bigger pots.",
            "conditions": {
                "happened": [
                    {
                        "event": "net_souplord_tea",
                        "option": "choose_the_correct_spoon",
                        "outcome": "critical_success",
                    }
                ]
            },
            "critical_success": "At the touch of the ladle the soup stands to attention, then fills exactly one hundred jars. They sell by lunch.",
            "success": "The soup knows a proper ladle when it meets one. It settles to a polite half pot.",
            "mild_success": "It slows to a trickle you can live with.",
            "mild_failure": "The ladle is very fine, and now also full for ever.",
            "failure": "You ladle for six hours. The pot doesn't notice.",
            "critical_failure": "The soup takes the ladle. You'll have to explain that to SoupLord, and clean the hall.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
        },
    ],
}
