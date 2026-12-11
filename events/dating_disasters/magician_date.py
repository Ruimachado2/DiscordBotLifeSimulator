# The Magician Who Won't Stop

EVENT = {
    "id": "date_magician",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "single"},
    "title": "The Magician Who Won't Stop",
    "description": (
        "Your date seemed lovely on Swoonly. In person, they are "
        "'The Astounding Marvello', and they have not stopped doing magic "
        "since you sat down.\n\n"
        "Your bread roll has become a dove. Your water is now in your "
        "pocket. The waiter has been sawn in half and seems fine about it."
    ),
    "options": [
        {
            "label": "Do a trick back",
            "description": "Fight magic with magic.",
            "success": "You pull a coin from behind Marvello's ear. They gasp, fall madly in love, and you start a double act that tours the country.",
            "failure": "You try the tablecloth trick. Every plate in the restaurant goes with it. Marvello applauds. The manager does not.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M", "money": "+XS"},
            "sets": {"partner": "dating"}
        },
        {
            "label": "Volunteer for everything",
            "description": "Be the best assistant they've ever had.",
            "success": "You float, vanish and reappear in a dessert trolley. It's the best night of your life, and the restaurant gives you free pudding.",
            "failure": "You're made to disappear and Marvello can't remember how to bring you back. You spend the evening in a cupboard in Swindon.",
            "checks": {"happiness": 1, "health": 1},
            "effects": {"happiness": "+L", "stress": "-S"}
        },
        {
            "label": "Make yourself disappear",
            "description": "Bathroom window. Classic escape.",
            "success": "You slip out unnoticed. Marvello thinks it's the greatest vanishing act they've ever seen and sends you a fan letter.",
            "failure": "You get stuck in the window. Marvello sees, assumes it's part of the act, and charges the restaurant for tickets.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"}
        },
        {
            "label": "Ask for a normal chat",
            "description": "'What do you do when you're not... this?'",
            "success": "Marvello takes off the cape, reveals they're an accountant called Dave, and you have a genuinely lovely evening.",
            "failure": "'What do I do?' they whisper, and pull 40 metres of scarves from their mouth. The answer, it turns out, is more magic.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "sets": {"partner": "dating"}
        }
    ]
}
