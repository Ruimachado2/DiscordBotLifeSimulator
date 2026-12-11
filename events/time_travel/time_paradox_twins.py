# There Are Two of You
# Follow-up to The Time Machine Microwave.

EVENT = {
    "id": "time_paradox_twins",
    "sets": {"flags": ["paradox_twins"]},
    "conditions": {"flags": ["time_traveller"]},
    "weight": 2,
    "once": True,
    "title": "There Are Two of You",
    "description": (
        "You wake up to find someone in your kitchen eating your cereal. It "
        "is you. Specifically, it is you from three weeks in the future, "
        "who used the microwave again and forgot how to go back.\n\n"
        "Future-you keeps saying \"don't eat the yoghurt\" in a haunted "
        "voice but refuses to explain why."
    ),
    "options": [
        {
            "label": "Share your life 50/50",
            "description": "One goes to work, one stays in bed.",
            "success": "The system works brilliantly. You've never been so well rested, and somehow you're twice as popular, because everyone keeps seeing you everywhere.",
            "failure": "You both turn up to the same party wearing the same outfit. Everyone thinks it's a magic trick. Then you both reach for the last sausage roll and start a fight with yourself.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "stress": "-M", "happiness": "+S"}
        },
        {
            "label": "Ask about the yoghurt",
            "description": "You need to know.",
            "success": "After much persuasion, future-you explains that the yoghurt is three months out of date. You bin it. A dark future of tummy aches is averted.",
            "failure": "Future-you is so cagey about it that you eat the yoghurt out of curiosity. This was the event future-you was trying to prevent. You both get a stomach ache, and you feel it twice.",
            "checks": {"intelligence": 1},
            "effects": {"health": "+L", "intelligence": "+S"}
        },
        {
            "label": "Send future-you back",
            "description": "Back into the microwave you go.",
            "success": "You set the timer to three weeks and future-you vanishes in a cloud of curry steam. They leave a thank-you note dated next month.",
            "failure": "You set the timer wrong and send future-you back to 1987. Moments later, an old photo in your family album changes to show someone who looks a lot like you wearing a mullet.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"stress": "-L", "happiness": "+S"}
        },
        {
            "label": "Start a magic act",
            "description": "\"The Amazing Teleporting Twin\".",
            "success": "You both perform on the pier, vanishing from one side of the stage and appearing at the other. Audiences go wild. The money is excellent, and you split it 50/50 with yourself.",
            "failure": "On opening night you both forget whose turn it is to disappear. You stand on stage staring at each other for ten minutes while a child in the front row explains the trick to everyone.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"money": "+S", "social": "+M"}
        }
    ]
}
