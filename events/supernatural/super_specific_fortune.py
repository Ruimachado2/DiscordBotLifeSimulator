# The Oddly Specific Fortune Teller

EVENT = {
    "id": "super_specific_fortune",
    "min_age": 16,
    "max_age": 100,
    "title": "The Oddly Specific Fortune Teller",
    "description": (
        "Madame Zelda, a fortune teller at the seaside pier, gazes into her "
        "crystal ball and gasps. \"On Tuesday at 4:17pm,\" she declares, \"a "
        "man named Clive will offer you a damp sandwich. Your fate depends "
        "on what you do next.\"\n\n"
        "It is Tuesday. It is 4:16pm. A man is walking towards you holding "
        "a sandwich. His name badge says CLIVE."
    ),
    "options": [
        {
            "label": "Accept the sandwich",
            "description": "Embrace destiny. And cucumber.",
            "success": "You take a bite. It's the best sandwich you've ever eaten. Clive turns out to own a sandwich empire and offers you a job as Chief Taster.",
            "failure": "The sandwich is exactly as damp as prophesied. You spend the evening regretting it, and Clive follows you home asking for a review.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": 8, "money": 8}
        },
        {
            "label": "Refuse the sandwich",
            "description": "Defy fate. Defy Clive.",
            "success": "You refuse. Somewhere, a destiny alarm goes off. Madame Zelda faints. You feel incredibly powerful and spend the week ignoring every horoscope out of spite.",
            "failure": "You refuse, and the universe does not like it. For the rest of the month, strangers keep appearing to offer you damp sandwiches. All of them are called Clive.",
            "checks": {"stress": -1},
            "effects": {"happiness": 6, "stress": -8}
        },
        {
            "label": "Ask Zelda for more details",
            "description": "Go back for the full forecast.",
            "success": "Zelda predicts next week's raffle numbers down to the last digit. You win a year's supply of pier doughnuts and a slightly used jet ski.",
            "failure": "Zelda's next prediction is that you will step in something at 4:32pm. You spend all afternoon frozen on a bench. At 4:32pm a seagull sorts it out from above.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": 10, "happiness": 5}
        },
        {
            "label": "Become a fortune teller too",
            "description": "How hard can it be?",
            "success": "You set up a booth next to Zelda's and announce vague but confident predictions. People love it. Zelda calls you her rival, which is the best compliment you've ever had.",
            "failure": "Your first prediction is that a customer will find love. He immediately falls into the sea. Your booth is shut down by the pier management within the hour.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": 8, "money": 6, "happiness": 4}
        }
    ]
}
