# Grown-up children object to the spells.

EVENT = {
    "id": "family_green_grandchildren",
    "title": "A Word About the Spells",
    "description": "Your grown-up children have called a meeting. On the table is a school photograph, in which one grandchild is distinctly green.",
    "forms": ["human"],
    "weight": 3,
    "conditions": {
        "flags": ["witch_powers"],
        # Nobody born this recently can have grown up and had children.
        "not_happened": [
            {
                "event": "rel_baby_question",
                "option": "let_s_have_a_baby",
                "outcome": "win",
                "within_days": 250,
            },
            {"event": "rel_surprise_twins", "within_days": 250},
        ],
        "children": {
            "min": 1,
        },
        "age": {
            "min": 55,
        },
    },
    "options": [
        {
            "label": "Promise to stop",
            "description": "Fingers crossed.",
            "critical_failure": "Your crossed fingers go off and the meeting turns green.",
            "failure": "Nobody believes you.",
            "mild_failure": "They draw up a contract.",
            "mild_success": "A truce over tea.",
            "success": "They believe you and let the children stay the weekend.",
            "critical_success": "You're so sincere that you're forgiven for everything since 1990.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
                "social": "-S",
            },
        },
        {
            "label": "Point out the child loves it",
            "description": "They asked for spots next.",
            "critical_failure": "The child changes their story.",
            "failure": "Visits are cancelled for a month.",
            "mild_failure": "A long silence.",
            "mild_success": "They admit it was quite funny.",
            "success": "The child gives a speech in your defence.",
            "critical_success": "They all ask for a go.",
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "happiness": "-M",
            },
        },
    ],
}
