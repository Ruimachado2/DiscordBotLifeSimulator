# Not a Squeak

EVENT = {
    "id": "ail_lost_voice",
    "title": "Not a Squeak",
    "description": "Your voice has gone. Where it was there is now a small dry rustle, like somebody opening crisps very far away.",
    "options": [
        {
            "label": "Communicate by notes",
            "description": "Big letters.",
            "critical_success": "Your notes are so witty that people start saving them, and your throat heals in the peace.",
            "success": "It works beautifully and nobody interrupts you once.",
            "mild_success": "You manage, apart from the handwriting.",
            "mild_failure": "Your note about soup is read as a note about soap.",
            "failure": "You run out of paper mid-argument.",
            "critical_failure": "A note meant for one person reaches the person it's about.",
            "effects": {
                "intelligence": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-M",
                "stress": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Gargle with salt water",
            "description": "Unpleasant but sensible.",
            "critical_success": "Your voice returns deeper and richer, like a radio announcer's.",
            "success": "By morning you're chattering again.",
            "mild_success": "You get a squeak back.",
            "mild_failure": "You swallow most of it.",
            "failure": "It stings dreadfully and helps nothing.",
            "critical_failure": "You use the descaler by mistake and are very poorly indeed.",
            "effects": {
                "health": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": "-M",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Shout through it",
            "description": "Force it out.",
            "critical_success": "It bursts back at full volume and you win an argument from last year.",
            "success": "It comes back with a great cough.",
            "mild_success": "You manage one loud word, and it's 'custard'.",
            "mild_failure": "A noise like a gate.",
            "failure": "You make it much worse and lose another two days.",
            "critical_failure": "You strain something important and a goose answers your noise.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-L",
                "stress": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "health": 1,
            },
        },
        {
            "label": "Enjoy the silence",
            "description": "Doctor's orders.",
            "critical_success": "A blissful day. People bring you ice cream and ask for nothing.",
            "success": "You rest and it creeps back.",
            "mild_success": "A quiet day, if a bit dull.",
            "mild_failure": "Someone takes your silence as agreement to help them move.",
            "failure": "Everyone assumes you're sulking.",
            "critical_failure": "You miss your chance to say 'no' and end up owning a tandem.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
                "social": "-S",
            },
            "difficulty": "easy",
            "money_lost": {
                "critical_failure": "-S",
            },
        },
    ],
}
