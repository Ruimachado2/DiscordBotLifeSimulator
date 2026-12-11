# First Love

EVENT = {
    "id": "first_love",
    "stages": ["teen", "young_adult"],
    "title": "First Love",
    "description": (
        "You've been texting someone for weeks. Late-night messages, "
        "inside jokes, the works. Tonight they finally ask: "
        "\"Want to go out this weekend?\"\n\n"
        "Your heart is pounding."
    ),
    "options": [
        {
            "label": "Say yes right away",
            "description": "No games. You like them.",
            "success": "The date is perfect. You can't stop smiling for days.",
            "failure": "The date is awkward and the texting slowly fizzles out.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+S", "stress": "+XS"}
        },
        {
            "label": "Play it cool",
            "description": "Wait an hour, then reply \"sure, why not\".",
            "success": "Your cool reply works. They seem even more interested.",
            "failure": "They take your reply as a lack of interest and ask someone else.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"}
        },
        {
            "label": "Ask your friends for advice",
            "description": "Screenshot the chat to the group.",
            "success": "Your friends hype you up and help you plan the perfect date.",
            "failure": "Your friends tease you so much that you get cold feet.",
            "conditions": {"social": {"min": 40}},
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+M", "stress": "-XS"}
        },
        {
            "label": "Say no",
            "description": "You're not ready for a relationship.",
            "success": "They understand, and you stay good friends.",
            "failure": "Things get weird between you and you lose a friend.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "intelligence": "+XS"}
        }
    ]
}
