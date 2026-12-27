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
            "conduct": "honest",
            "description": "Do it the right way.",
            "critical_success": "You get the top mark in the year and the teacher reads your answers out as an example. The cheaters stare at their shoes.",
            "success": "You earn your grade fair and square, and it feels great.",
            "mild_success": "You pass with a decent grade. Not the best, but it's all yours, and you finally understand fractions.",
            "mild_failure": "You only just scrape a pass. You studied the wrong chapter, very thoroughly.",
            "failure": "You study hard but still get a worse grade than the cheaters.",
            "critical_failure": "You study so hard you fall asleep in the exam and drool on your answer sheet. The teacher holds it up with tongs.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "stress": "+S"},
        },
        {
            "label": "Use the answer key",
            "description": "Work smarter, not harder.",
            "critical_success": "You ace the final, the other cheaters get caught copying each other, and somehow you're the only one nobody suspects.",
            "success": "You ace the final without opening a book.",
            "mild_success": "The key mostly works. Half of it was for a different exam, so you get a respectable grade and a strong sense of luck.",
            "mild_failure": "The key is for last year's exam. You guess the rest and scrape a low mark, and the teacher gives you a long, thoughtful look.",
            "failure": "The teacher spots identical answers. You're called to the principal's office.",
            "critical_failure": "You copy the key so faithfully you also copy the teacher's note at the bottom: 'hide this'. You're suspended and your parents are called in.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "sets": {"personality": {"curious": "-1"}},
        },
        {
            "label": "Report it to a teacher",
            "conduct": "honest",
            "description": "Cheating isn't fair on anyone.",
            "critical_success": "The exam is rewritten, the teacher thanks you in private, and you get a glowing reference that follows you for years.",
            "success": "The exam is rewritten and the teacher quietly thanks you.",
            "mild_success": "The exam is rewritten, but the new one is harder. Everyone moans, but nobody knows it was you. You feel quietly smug.",
            "mild_failure": "The teacher thanks you but does nothing. The cheaters do brilliantly and someone has worked out who told. Lunch is lonely for a week.",
            "failure": "Word gets out that you snitched. People stop talking to you.",
            "critical_failure": "The teacher decides YOU stole the key. You spend a week in detention while the real culprit gets a certificate for honesty.",
            "checks": {"social": 1},
            "effects": {"intelligence": "+XS", "happiness": "+S", "social": "+XS"},
        },
        {
            "label": "Start a study group instead",
            "description": "Convince everyone to learn it together.",
            "critical_success": "The study group becomes legendary. Everyone passes with top marks, and a teacher starts sitting in to take notes.",
            "success": "The group works so well that everyone passes without cheating.",
            "mild_success": "Half the group studies hard and passes well. The other half eats crisps and scrapes through anyway. Mostly a success.",
            "mild_failure": "The group meets twice, then becomes a group chat that only posts memes. You learn a great deal about memes.",
            "failure": "The study group turns into a gossip session.",
            "critical_failure": "Someone brings the answer key to the study group 'for reference'. The whole group is caught, and everyone gets detention, including you.",
            "conditions": {"social": {"min": 35}},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"intelligence": "+M", "social": "+M"},
        },
    ],
}
