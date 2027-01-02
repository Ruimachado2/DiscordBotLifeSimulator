# Lonely Hearts in the Window

EVENT = {
    "id": "date_newsagent_card",
    "stages": ["adult", "senior"],
    "conditions": {
        "partner": "single",
    },
    "weight": 2,
    "title": "Lonely Hearts in the Window",
    "description": "The newsagent has cards in the window: a sofa for sale, a lost budgie, and one that reads 'Seeking company. Must like marmalade.'",
    "options": [
        {
            "label": "Answer the card",
            "description": "You do like marmalade.",
            "critical_success": "You talk until the jar is empty. They take the card out of the window that very afternoon.",
            "success": "They're kind, funny and only a bit too serious about orange peel. You're seeing each other now.",
            "mild_success": "You disagree about thick-cut marmalade and keep meeting to argue about it. It's definitely a relationship.",
            "mild_failure": "They wanted someone who makes it, not just eats it.",
            "failure": "It was last year's card, and they've since married the budgie finder.",
            "critical_failure": "The card was for the newsagent's aunt, who keeps you for four hours of photographs.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "happiness": 1,
            },
        },
        {
            "label": "Write your own card",
            "description": "Be honest about your snoring.",
            "critical_success": "Your card is so charming there's a queue. You pick the best one and you're very happy together.",
            "success": "One reply arrives on lilac paper. It's the start of something, and you're an item.",
            "mild_success": "The only reply corrects your spelling, but they turn out lovely and you're going out.",
            "mild_failure": "The only reply is about the sofa.",
            "failure": "No replies. The newsagent charges you for a second week.",
            "money_lost": {
                "failure": "-XS",
            },
            "critical_failure": "The newsagent puts it under 'Lost'.",
            "sets": {
                "partner": "dating",
                "flags": ["mood_in_love"],
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+XS",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Buy the sofa instead",
            "description": "A more reliable companion.",
            "critical_success": "There's a small fortune in loose change down the back.",
            "money_gained": {
                "critical_success": "+S",
            },
            "success": "A comfy, honest sofa.",
            "mild_success": "It's comfy on one side.",
            "mild_failure": "It smells faintly of dog.",
            "failure": "It doesn't fit through the door and lives in the hall.",
            "critical_failure": "It has a resident, who is a mouse, who has no intention of leaving.",
            "effects": {
                "happiness": "+M",
                "money": "-S",
            },
        },
        {
            "label": "Look for the budgie",
            "description": "Somebody is missing it.",
            "critical_success": "The budgie lands on your head, and the street cheers you all the way to its owner.",
            "success": "You tempt it down with bird seed. The neighbours are delighted.",
            "mild_success": "You find it, after quite a climb.",
            "mild_failure": "You follow a sparrow for an hour.",
            "failure": "You get stuck on a shed roof.",
            "critical_failure": "You bring home the wrong budgie, and now there's a hunt for that one too.",
            "conduct": "kind",
            "effects": {
                "happiness": "+S",
                "fitness": "+S",
            },
            "checks": {
                "fitness": 1,
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
                "success": {
                    "neighbours": "+1",
                },
            },
        },
    ],
}
