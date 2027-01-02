# The Crick

EVENT = {
    "id": "ail_crick_in_the_neck",
    "title": "The Stiff Neck",
    "description": "You woke with your head tilted to the left and it has chosen to stay there. The whole world is now slightly downhill.",
    "options": [
        {
            "label": "Twist it back sharply",
            "description": "One good crunch.",
            "critical_success": "CRUNCH. You're an inch taller and have never felt better.",
            "success": "A click, a wince and you're straight again.",
            "mild_success": "It's now only a little bit to the left.",
            "mild_failure": "Now it's tilted to the right.",
            "failure": "It locks looking over your shoulder.",
            "critical_failure": "Something snaps and you have to be carried to bed, unable to move.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": -25,
                "stress": 15,
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Apply a hot water bottle",
            "description": "Patience.",
            "critical_success": "The warmth is so lovely that you nap, and wake up straight and cheerful.",
            "success": "By evening you can look both ways.",
            "mild_success": "You can look mostly both ways.",
            "mild_failure": "The bottle cools before it does any good.",
            "failure": "The bottle leaks down your back.",
            "critical_failure_effects": {"health": -22},
            "critical_failure": "The bottle bursts, scalding and soaking at once.",
            "effects": {
                "health": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Tilt everything else to match",
            "description": "Pictures, table, the lot.",
            "critical_success": "Visitors say it looks clever and modern, and your neck slowly gets straight again.",
            "success": "It's very comfortable once the shelves are done.",
            "mild_success": "The pictures look fine but the soup doesn't.",
            "mild_failure": "Things roll off other things all day.",
            "failure": "You spend the day crawling after peas.",
            "critical_failure": "The bookcase follows your lead all the way to the floor.",
            "effects": {
                "happiness": "+S",
                "intelligence": "+XS",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Go about your day sideways",
            "description": "It's a look.",
            "critical_success": "People think you're listening very closely and tell you wonderful things.",
            "success": "Everyone assumes you're being thoughtful.",
            "mild_success": "You manage, though cups are tricky.",
            "mild_failure": "You walk into the same door twice.",
            "failure": "Someone takes your tilt for sarcasm and is deeply hurt.",
            "critical_failure": "You fall off the kerb on the low side.",
            "effects": {
                "social": "+S",
            },
            "failure_effects": {
                "social": "-S",
                "health": "-XS",
            },
            "checks": {
                "social": 1,
            },
        },
    ],
}
