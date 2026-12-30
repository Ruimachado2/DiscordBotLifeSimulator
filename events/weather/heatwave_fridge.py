# The Heatwave

EVENT = {
    "id": "wx_heatwave_shop_freezer",
    "title": "The Heatwave",
    "description": "It's so hot that the tarmac is soft and the post has curled. The only cool place in town is the frozen aisle of the corner shop.",
    "options": [
        {
            "label": "Live in the frozen aisle",
            "description": "Browse the peas. Slowly.",
            "critical_success": "The shopkeeper enjoys the company, gives you a free lolly and a shift of pay for minding the till.",
            "success": "A blissful, chilly afternoon among the fish fingers.",
            "mild_success": "You get twenty minutes before the looks start.",
            "mild_failure": "You're asked to buy something or go.",
            "failure": "You lean on the glass and it cracks.",
            "critical_failure": "You fall asleep in the chest freezer and wake as a talking point.",
            "effects": {
                "stress": "-M",
                "health": "+S",
            },
            "failure_effects": {
                "health": "-S",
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
            "success": "A tidy little profit and many grateful throats.",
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
                "critical_success": "+L",
                "success": "+M",
                "mild_success": "+XS",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Go for a run anyway",
            "description": "Discipline.",
            "critical_success": "You run like a whippet in the shimmer, and feel invincible.",
            "success": "Hot but heroic.",
            "mild_success": "You walk most of it and count it.",
            "mild_failure": "You end up face down in a paddling pool.",
            "failure": "The sun gets you and you see two of everything.",
            "critical_failure": "You keel over on the green and are revived with a hose.",
            "effects": {
                "fitness": "+L",
            },
            "failure_effects": {
                "health": "-L",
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
            "critical_success": "You're so serene that inspiration strikes, and you jot down an idea worth money.",
            "success": "Cool toes, cool head.",
            "mild_success": "The water warms up quickly.",
            "mild_failure": "You step out and skid.",
            "failure": "The bowl still had washing-up in it.",
            "critical_failure": "You doze off and wake redder than a pillar box.",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
