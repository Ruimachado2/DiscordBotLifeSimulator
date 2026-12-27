# The Gym Chads hear about the cake.

EVENT = {
    "id": "chads_cheat_day",
    "title": "Cheat Day",
    "description": "The Gym Chads have heard about your cake. They're on the step in their vests, holding tiny forks and trembling.",
    "weight": 3,
    "conditions": {
        "flags": ["item_gym", "item_artefact_cake"],
    },
    "options": [
        {
            "label": "Let them in",
            "description": "It grows back. Probably.",
            "critical_failure": "They eat the table as well.",
            "failure": "They eat too much and blame you, gently.",
            "mild_failure": "Icing on every surface.",
            "mild_success": "A happy, sticky afternoon.",
            "success": "The finest cheat day in living memory.",
            "critical_success": "They declare you a legend and carry you round the block.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "rep": {
                    "gym_chads": "+2",
                },
            },
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Hold the line",
            "description": "Think of their abs.",
            "critical_failure": "One of them cries until the neighbours complain.",
            "failure": "They're gently disappointed.",
            "mild_failure": "They stare through the window.",
            "mild_success": "They thank you, bravely.",
            "success": "They respect your discipline and do squats about it.",
            "critical_success": "You've saved them from themselves. They'll never forget it.",
            "checks": {
                "stress": -1,
            },
            "sets": {
                "rep": {
                    "gym_chads": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "gym_chads": "-1",
                },
            },
            "effects": {
                "fitness": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
