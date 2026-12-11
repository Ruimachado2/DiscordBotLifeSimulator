# The Great Spoon Debate

EVENT = {
    "id": "net_spoon_war",
    "title": "The Great Spoon Debate",
    "description": (
        "A stranger called xX_SoupLord_Xx replied to your post on "
        "Threadlo saying you hold a spoon 'like a medieval peasant'. You "
        "replied. They replied. That was nine days ago.\n\n"
        "The thread now has 80,000 comments, two lawyers, a mathematician "
        "and a historian. Your local news wants a statement."
    ),
    "options": [
        {
            "label": "Write a 40-page rebuttal",
            "description": "With footnotes. And diagrams.",
            "success": "Your essay 'On the Correct Holding of Spoons' is so convincing that a university adds it to the syllabus. SoupLord apologises in rhyme.",
            "failure": "SoupLord replies with a 41-page rebuttal. Page 41 is just a photo of you eating soup badly. It is devastating.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+L", "happiness": "+M", "stress": "+S"}
        },
        {
            "label": "Challenge them to a soup-off",
            "description": "Settle it in person. Bowls at dawn.",
            "success": "You meet in a car park with 300 spectators. You eat the soup flawlessly. SoupLord turns out to be a lovely retired teacher and you become best friends.",
            "failure": "You spill minestrone on your shirt within four seconds. The video is titled 'Peasant Confirmed'. It is shown at your cousin's wedding.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M", "stress": "-XS"}
        },
        {
            "label": "Switch to chopsticks",
            "description": "Rise above spoons entirely.",
            "success": "You post a video eating soup with chopsticks. It takes six hours but the internet declares you a legend. SoupLord logs off forever.",
            "failure": "You've been eating one bowl of soup for three days now. You are very hungry and very stubborn.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"social": "+M", "happiness": "+M"}
        },
        {
            "label": "Log off and go outside",
            "description": "Touch some grass. Literally.",
            "success": "You go for a long walk, feel at peace, and come back to find the thread has moved on to arguing about forks.",
            "failure": "Someone recognises you in the park and shouts 'PEASANT GRIP!' A small crowd forms. A child hands you a spoon to demonstrate.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "health": "+S"}
        }
    ]
}
