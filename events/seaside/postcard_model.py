# The Hole in the Board

EVENT = {
    "id": "sea_cheek_cutout",
    "title": "The Hole in the Board",
    "description": "There is a painted board on the front with a hole for your face: a mermaid, a strongman and a very large prawn. Somebody has to choose.",
    "options": [
        {
            "label": "Be the mermaid",
            "description": "Obviously.",
            "critical_success": "A tourist board photographer snaps you and pays to use it on posters.",
            "success": "A radiant mermaid. The picture goes on the mantelpiece.",
            "mild_success": "A nice picture, apart from your eyes.",
            "mild_failure": "Your head gets a bit stuck.",
            "failure": "You're stuck until the man comes with butter.",
            "critical_failure": "The board falls face first with you still in it.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Be the strongman",
            "description": "Pull a tough face.",
            "critical_success": "You look so convincing that someone asks you to open a jar, and you actually do.",
            "success": "You look like a real champion.",
            "mild_success": "You look more surprised than strong.",
            "mild_failure": "The hole is at knee height for you.",
            "failure": "You pull a muscle pulling the face.",
            "critical_failure": "The board tips and you have to hold it up until help comes, which is a while.",
            "effects": {
                "happiness": "+S",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": "-M",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Be the prawn",
            "description": "Somebody must.",
            "critical_success": "It's the best photograph ever taken on the front. Copies sell all summer and you get some of the money.",
            "success": "People queue to laugh with you.",
            "mild_success": "A decent prawn.",
            "mild_failure": "Your friends use it on everything.",
            "failure": "It ends up on your library card, and they won't let you change it.",
            "critical_failure": "A gull attacks the prawn, and the prawn is you.",
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "happiness": "-M",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+XS",
            },
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Take the picture for a stranger",
            "description": "Stay behind the camera.",
            "critical_success": "They turn out to be generous, charming and keen to buy you both a fish supper.",
            "success": "A kindness that brightens both your days.",
            "mild_success": "Your thumb is in most of it.",
            "mild_failure": "You cut off their head, which was the point of the board.",
            "failure": "You drop their camera.",
            "critical_failure": "You step back for a wider shot, off the promenade, and have to pay for their camera.",
            "effects": {
                "social": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-S",
            },
            "conduct": "kind",
            "difficulty": "easy",
        },
    ],
}
