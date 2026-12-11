# The Immortality Smoothie

EVENT = {
    "id": "zombie_smoothie",
    "conditions": {"form": "human"},
    "weight": 0.12,
    "once": True,
    "title": "The Immortality Smoothie",
    "description": (
        "A new juice bar has opened called LIVE FOREVER. The man behind "
        "the counter is very grey, quite stiff and has one ear held on "
        "with a plaster.\n\n"
        "'Try our immortality smoothie,' he groans. 'Kale, ginger and a "
        "secret ingredient.' The secret ingredient is moving."
    ),
    "options": [
        {
            "label": "Drink the whole thing",
            "description": "Immortality and five-a-day.",
            "success": "It tastes of mud and pennies. You feel nothing. Then, at midnight, you feel nothing at all. Your heart has stopped. You're a zombie.",
            "failure": "You throw up immediately. Your body knows better than you do.",
            "checks": {"health": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"health": "-S"},
            "sets": {"form": "zombie"}
        },
        {
            "label": "Just a small taste",
            "description": "One sip can't hurt.",
            "success": "One sip. It's disgusting. You leave with a free loyalty card and your heartbeat.",
            "failure": "One sip is plenty. Your skin goes grey by teatime. Your toe falls off on Thursday.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+XS"},
            "failure_sets": {"form": "zombie"}
        },
        {
            "label": "Report the juice bar",
            "description": "That ingredient was definitely moving.",
            "success": "Health inspectors close it down within the hour. The juice man shuffles off down the high street, very slowly.",
            "failure": "The health inspector is also a zombie. He gives the place five stars.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"social": "+S", "stress": "-S"}
        },
        {
            "label": "Order a normal coffee",
            "description": "Do you have oat milk?",
            "success": "He grunts and makes you a perfectly good flat white. It's the best coffee in town. You go back every week.",
            "failure": "The oat milk is not oat milk. Nobody will tell you what it is.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "money": "-XS"},
            "failure_effects": {"health": "-S"},
            "failure_sets": {"form": "zombie"}
        }
    ]
}
