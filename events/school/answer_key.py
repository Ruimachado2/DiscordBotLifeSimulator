# The Answer Key

EVENT = {
    "id": "answer_key",
    "stages": ["teen"],
    "title": "The Answer Key",
    "description": (
        "A classmate pulls you aside in the corridor. They have a copy "
        "of the answer key for next week's final, taken from the "
        "teacher's desk, and they're willing to share.\n\n"
        "Nobody would ever know. Probably."
    ),
    "options": [
        {
            "label": "Study honestly",
            "description": "Do it the right way.",
            "success": "You earn your grade fair and square, and it feels great.",
            "failure": "You study hard but still get a worse grade than the cheaters.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "stress": "+S"}
        },
        {
            "label": "Use the answer key",
            "description": "Work smarter, not harder.",
            "success": "You ace the final without opening a book.",
            "failure": "The teacher spots identical answers. You're called to the principal's office.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"}
        },
        {
            "label": "Report it to a teacher",
            "description": "Cheating isn't fair on anyone.",
            "success": "The exam is rewritten and the teacher quietly thanks you.",
            "failure": "Word gets out that you snitched. People stop talking to you.",
            "checks": {"social": 1},
            "effects": {"intelligence": "+XS", "happiness": "+S", "social": "+XS"}
        },
        {
            "label": "Start a study group instead",
            "description": "Convince everyone to learn it together.",
            "success": "The group works so well that everyone passes without cheating.",
            "failure": "The study group turns into a gossip session.",
            "conditions": {"social": {"min": 35}},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"intelligence": "+M", "social": "+M"}
        }
    ]
}
