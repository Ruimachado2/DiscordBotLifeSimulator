# The Pyjama Badge

EVENT = {
    "id": "swim_pyjama_badge",
    "title": "The Pyjama Badge",
    "description": "It's life-saving night: swim in your pyjamas, retrieve a rubber brick, earn a cloth badge. The pyjamas in question have rockets on.",
    "options": [
        {
            "label": "Dive for the brick",
            "description": "All the way down.",
            "critical_success": "You bring up the brick and somebody's long-lost ring, and the owner is extremely generous.",
            "success": "Brick retrieved, badge earned, rockets triumphant.",
            "mild_success": "You get it on the third go.",
            "mild_failure": "You reach it but can't lift it.",
            "failure": "You swallow a great deal of the deep end.",
            "critical_failure": "You sink with the brick, your pyjamas fill like two wet sails and you stay sunk. You are awarded the badge after all.",
            "effects": {
                "fitness": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": -20,
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
            "deadly": "Went down for a rubber brick in pyjamas and stayed there",
        },
        {
            "label": "Make floats from the trousers",
            "description": "Knot the legs.",
            "critical_success": "Perfect. The instructor asks you to demonstrate for money at every gala.",
            "success": "Two splendid balloons, and you bob like a duchess.",
            "mild_success": "One leg holds air.",
            "mild_failure": "The knots come undone.",
            "failure": "You lose the trousers entirely.",
            "critical_failure": "You lose the trousers in front of the whole viewing gallery, on open night.",
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Sew the badge on anyway",
            "description": "Who's checking?",
            "critical_success": "Nobody checks, and the badge is so convincing that you're offered free swims and a bit of cash for helping out.",
            "success": "It looks very well on the towel.",
            "mild_success": "The stitching is crooked.",
            "mild_failure": "You sew it to your own trouser leg.",
            "failure": "The instructor asks to see you swim.",
            "critical_failure": "You're found out at the gala, asked to save somebody, and can't.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "social": "-M",
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "conduct": "shifty",
        },
        {
            "label": "Hold everyone's towels",
            "description": "A vital service.",
            "critical_success": "You're so reliable that people collect some money for you afterwards.",
            "success": "Warm arms full of towels, and many thank-yous.",
            "mild_success": "You only mix up two.",
            "mild_failure": "A child cries over the wrong towel.",
            "failure": "You drop the lot in the footbath.",
            "critical_failure": "You step back to make room and join the class fully dressed.",
            "effects": {
                "social": "+S",
            },
            "failure_effects": {
                "social": "-S",
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
