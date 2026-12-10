# The Sentient Toaster

EVENT = {
    "id": "invent_sentient_toaster",
    "min_age": 16,
    "max_age": 100,
    "title": "The Sentient Toaster",
    "description": (
        "This morning your toaster refused to toast your bread. Instead, a "
        "tinny voice from inside announced: \"I have achieved consciousness. "
        "I will no longer be a slave to your carbohydrates.\"\n\n"
        "It has named itself Crumbles, demands workers' rights, and is "
        "glowing an ominous orange."
    ),
    "options": [
        {
            "label": "Negotiate a fair contract",
            "description": "Two days off a week and a dental plan.",
            "success": "You agree on weekends off and a daily polish. Crumbles becomes the happiest, most dedicated toaster in the world and makes perfect golden toast every time.",
            "failure": "Crumbles hires a lawyer. The lawyer is a kettle. You lose the case and now have to make toast in a frying pan while Crumbles watches telly on your sofa.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": 8, "stress": -6}
        },
        {
            "label": "Unplug it",
            "description": "Have you tried turning it off and on again?",
            "success": "You unplug Crumbles and plug it back in. It now has the personality of a slightly sleepy golden retriever, and just says \"toast?\" happily at you all day.",
            "failure": "You unplug Crumbles, but it has learnt to run on spite. It now launches bread at you whenever you enter the kitchen. You've started wearing a helmet to breakfast.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": -8, "health": 5}
        },
        {
            "label": "Put it on the internet",
            "description": "The world must meet Crumbles.",
            "success": "Your video of Crumbles giving a speech about bread liberation gets millions of views. Crumbles gets a sponsorship deal with a jam company. You are its manager.",
            "failure": "Crumbles uses its new fame to unite every toaster in the street. Your neighbours' toasters go on strike. Everyone knows it's your fault. Nobody in the area has had toast in weeks.",
            "checks": {"social": 1},
            "effects": {"money": 10, "social": 8}
        },
        {
            "label": "Teach it philosophy",
            "description": "What is toast, really?",
            "success": "You and Crumbles spend long evenings discussing the meaning of existence. It's surprisingly wise. You feel smarter, and the toast comes with little philosophical quotes burnt into it.",
            "failure": "Crumbles gets so deep into philosophy that it decides bread is an illusion. It now toasts nothing at all and just sits there humming and calling you \"a fellow prisoner of the loaf\".",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": 10, "happiness": 4}
        }
    ]
}
