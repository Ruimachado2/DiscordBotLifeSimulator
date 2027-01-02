# Ms Hartigan, Room 4

EVENT = {
    "id": "folk_faces_council",
    "weight": 0.6,
    "faction": "council",
    "title": "Ms Hartigan, Room 4",
    "description": "Ms Hartigan, who has run the council's Room 4 since before it had a carpet, calls your number.",
    "options": [
        {
            "label": "Bring her a biscuit",
            "description": "Sociable.",
            "critical_success": "She stamps everything you have ever wanted stamped.",
            "success": "A rare smile.",
            "mild_success": "A nod.",
            "mild_failure": "Biscuits are Room 6.",
            "failure": "Crumbs on the file.",
            "critical_failure": "Your file is now 'under biscuit review'.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask an honest question",
            "description": "Useful.",
            "critical_success": "She answers it, fully, and colleagues come to watch.",
            "success": "A clear answer.",
            "mild_success": "A leaflet with the answer in.",
            "mild_failure": "Come back Tuesday.",
            "failure": "The hatch shuts.",
            "critical_failure": "You're sent to Room 9, which is Room 4 from behind.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
