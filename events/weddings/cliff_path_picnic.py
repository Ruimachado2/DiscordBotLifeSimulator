# The Picnic with a Box in It

EVENT = {
    "id": "wed_cliff_path_picnic",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "partner": "dating",
        "age": {
            "min": 18,
        },
    },
    "weight": 3,
    "title": "The Picnic with a Box in It",
    "description": "You've carried a small box up the cliff path all morning. {partner} has sat down on the rug and is looking at the view.",
    "options": [
        {
            "label": "Get down on one knee",
            "description": "Now or never.",
            "critical_success": "They say yes, and a lighthouse sounds its horn. You marry in a tiny chapel with the windows open.",
            "success": "They say yes. The wedding follows as soon as there's a free Saturday.",
            "mild_success": "They say yes, though you knelt in a pasty. You're married before the stain comes out.",
            "mild_failure": "You kneel in a thistle and can't get the words out past the yelping.",
            "failure": "They say they need longer than one picnic.",
            "critical_failure": "The box goes over the edge, then the basket.",
            "sets": {
                "partner": "married",
            },
            "effects": {
                "happiness": "+XL",
            },
            "checks": {
                "stress": -1,
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Hide it in the scotch eggs",
            "description": "Surprise them.",
            "critical_success": "They open the egg, gasp and say yes. It's the only proposal anyone has heard of in an egg, and the wedding is just as good.",
            "success": "They find it and say yes. You're married by autumn, with scotch eggs at the reception.",
            "mild_success": "They find it with a tooth, but still say yes. You're married.",
            "mild_failure": "You can't remember which egg.",
            "failure": "They give that egg to a dog.",
            "critical_failure": "You eat that egg yourself.",
            "sets": {
                "partner": "married",
            },
            "effects": {
                "happiness": "+L",
                "stress": "-S",
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": 20,
                "health": "-XS",
            },
        },
        {
            "label": "Save it for another day",
            "description": "The wind's too strong.",
            "critical_success": "It's such a perfect afternoon that nothing needed adding.",
            "success": "A lovely picnic.",
            "mild_success": "A lovely, sandy picnic.",
            "mild_failure": "You're quiet all day, and they notice.",
            "failure": "They spot the box and pretend not to, coldly.",
            "critical_failure": "They find the box, assume it's for somebody else and walk home ahead.",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Race them down the hill",
            "description": "Run until you're less nervous.",
            "critical_success": "You arrive together, laughing, and collapse in the grass.",
            "success": "You win, narrowly.",
            "mild_success": "You lose, happily.",
            "mild_failure": "You twist an ankle a little.",
            "failure": "You roll most of the way.",
            "deadly": "Rolled down a cliff path, through a gorse bush and on",
            "critical_failure": "You roll all of the way, through the gorse bush and out the other side, which is the edge. {partner} waits at the bottom of the path, winning.",
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "checks": {
                "fitness": 1,
            },
            "difficulty": "easy",
            "failure_effects": {
                "health": "-S",
            },
        },
    ],
}
