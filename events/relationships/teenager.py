# Your Teenager Hates You

EVENT = {
    "id": "rel_kid_teenager",
    "stages": ["adult"],
    "min_age": 38,
    "max_age": 58,
    "conditions": {"children": {"min": 1}},
    "title": "Your Teenager Hates You",
    "description": (
        "Your kid has turned into a teenager overnight. They communicate "
        "only in sighs. They have dyed their hair the colour of a "
        "highlighter.\n\n"
        "Today they told you that you are 'literally so embarrassing' "
        "because of the way you breathe."
    ),
    "options": [
        {
            "label": "Become the cool parent",
            "description": "Learn the slang. Get a skateboard.",
            "success": "Against all odds, your skateboard trick goes viral at their school. You are briefly, impossibly cool.",
            "failure": "You say 'yeet' at the dinner table. Your teenager leaves the room, the house, possibly the country.",
            "checks": {"social": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-M", "health": "-XS"}
        },
        {
            "label": "Give them space",
            "description": "They'll come back around.",
            "success": "Two weeks later they ask for help with their homework. And then they stay to chat. It's a miracle.",
            "failure": "You give them so much space they forget you live there.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"}
        },
        {
            "label": "Embarrass them on purpose",
            "description": "If you're embarrassing anyway, commit.",
            "success": "You show up at the school gates in a matching highlighter wig. Their friends think it's hilarious. Your kid, secretly, does too.",
            "failure": "They don't speak to you for a month. The wig is burned in a small ceremony.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"}
        },
        {
            "label": "Family camping trip",
            "description": "No phones. No signal. Just nature.",
            "success": "After two days of sulking they catch their first fish and can't stop grinning. Best holiday ever.",
            "failure": "It rains for four days. The tent floats away. Your teenager says 'I told you so' 312 times.",
            "checks": {"health": 1, "social": 1},
            "effects": {"money": "-S", "happiness": "+M", "social": "+M"}
        }
    ]
}
