# The aliens have heard the single.

EVENT = {
    "id": "services_alien_fans",
    "title": "We Have Notes",
    "description": "A coach party of six-armed tourists has recognised you. They've heard the single. They loved it. They have prepared, between them, four hundred notes.",
    "place": "galactic_services",
    "weight": 3,
    "conditions": {
        "flags": ["signed_rockstar"],
    },
    "options": [
        {
            "label": "Play it for them",
            "description": "By the pick and mix sweets.",
            "critical_failure": "They add a second volume of notes, mostly underlined.",
            "failure": "They leave at the chorus, politely.",
            "mild_failure": "They sing a different version over you.",
            "mild_success": "They clap with most of their hands.",
            "success": "A triumph. The tips rain down in useful currencies.",
            "critical_success": "The whole mall joins in, and a label from three stars over wants you.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "money": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-M",
            },
        },
        {
            "label": "Take the notes graciously",
            "description": "Every artist needs feedback.",
            "critical_failure": "Note one is about your face.",
            "failure": "You argue with note twelve until closing.",
            "mild_failure": "You nod for so long that you nod off.",
            "mild_success": "Some of them are useful.",
            "success": "One note fixes a song you've been stuck on for months.",
            "critical_success": "Note four hundred is perfect. You may never write anything better.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
