# The Cat Has Opinions

EVENT = {
    "id": "pet_genius_cat",
    "min_age": 16,
    "max_age": 100,
    "title": "The Cat Has Opinions",
    "description": (
        "You come home to find your cat, Professor Biscuits, sitting at your "
        "laptop. It has finished your tax return, corrected three of your "
        "emails and left a sticky note that just says \"Do better.\"\n\n"
        "It is now looking at you the way a teacher looks at a student who "
        "has eaten the glue."
    ),
    "options": [
        {
            "label": "Ask it for life advice",
            "description": "It clearly knows things.",
            "success": "Professor Biscuits draws you a flowchart in the litter tray. It is the most useful document you have ever seen. Your life improves overnight.",
            "failure": "The cat listens to your problems, sighs heavily, and knocks your phone off the table. Somehow you feel worse than if it had actually said something.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": 10, "happiness": 5}
        },
        {
            "label": "Put it to work",
            "description": "That brain could pay the rent.",
            "success": "You set the cat up as a freelance accountant. Clients love it. It insists on being paid in tuna, and frankly so do you.",
            "failure": "The cat starts its own firm, poaches all your clients and sends you an invoice for 'emotional labour'.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": 12, "social": 4}
        },
        {
            "label": "Reassert dominance",
            "description": "You pay for the food here.",
            "success": "You stand tall and declare yourself head of the household. The cat blinks slowly. It is willing to let you believe this. For now.",
            "failure": "The cat calmly changes the Wi-Fi password. You do not know the new one. Nobody knows the new one. Except the cat.",
            "checks": {"happiness": 1},
            "effects": {"happiness": 8, "stress": -5}
        },
        {
            "label": "Enrol yourself in its classes",
            "description": "If you can't beat it, learn from it.",
            "success": "Night school with Professor Biscuits is tough but fair. You graduate top of a class of one. The cat gives you a dead mouse as a diploma.",
            "failure": "You fail the entrance exam. The exam was a single cardboard box. You still don't know what the right answer was.",
            "conditions": {"intelligence": {"min": 40}},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": 12, "stress": -4}
        }
    ]
}
