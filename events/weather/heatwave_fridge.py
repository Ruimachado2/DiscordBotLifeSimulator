# The Heatwave

EVENT = {
    "id": "wx_heatwave_shop_freezer",
    "title": "The Heatwave",
    "description": "It's so hot that the road is going soft and the post has curled. The only cool place in town is the frozen aisle of the corner shop.",
    "options": [
        {
            "label": "Live in the frozen aisle",
            "description": "Browse the peas. Slowly.",
            "critical_success": "The shopkeeper enjoys the company, gives you a free lolly and pays you to mind the till.",
            "success": "A blissful, chilly afternoon among the fish fingers.",
            "mild_success": "You get twenty minutes before the looks start.",
            "mild_failure": "You're asked to buy something or go.",
            "failure": "You lean on the glass and it cracks.",
            "critical_failure": "You fall asleep in the chest freezer and wake up with everyone talking about you.",
            "effects": {
                "stress": "-M",
                "health": "+S",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "failure": "-S",
            },
        },
        {
            "label": "Sell cold squash from the step",
            "description": "Get rich.",
            "critical_success": "You sell out in an hour and go back for three more jugs.",
            "success": "You make a bit of money and lots of thirsty people are happy.",
            "mild_success": "You break even and drink the rest.",
            "mild_failure": "The ice melts before the first customer.",
            "failure": "You knock the jug over your takings.",
            "critical_failure": "The wasps find you, and they never leave.",
            "effects": {
                "social": "+S",
                "money": "-XS",
            },
            "failure_effects": {
                "stress": "+M",
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
                "mild_success": "+XS",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Go for a run anyway",
            "description": "Discipline.",
            "critical_success": "You run like a racing dog through the hot air, and feel that nothing can stop you.",
            "success": "Hot but heroic.",
            "mild_success": "You walk most of it and count it.",
            "mild_failure": "You end up face down in a paddling pool.",
            "failure": "The sun gets you and you see two of everything.",
            "critical_failure": "You fall over on the green and are woken with a hose.",
            "effects": {
                "fitness": "+L",
            },
            "failure_effects": {
                "health": -25,
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
                "health": 1,
            },
        },
        {
            "label": "Sit with your feet in a washing-up bowl",
            "description": "Simple.",
            "critical_success": "You're so calm that a great idea arrives, and you write down something worth money.",
            "success": "Cool toes, cool head.",
            "mild_success": "The water warms up quickly.",
            "mild_failure": "You step out and skid.",
            "failure": "The bowl still had washing-up in it.",
            "critical_failure": "You doze off and wake up redder than a post box.",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "health": -15,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
