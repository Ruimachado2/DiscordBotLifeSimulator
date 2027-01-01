# The partner gets suspicious after a new lover on the side.

EVENT = {
    "id": "reaction_partner_smells_perfume",
    "reaction": "lover",
    "followup_only": True,
    "conditions": {
        "partner": ["dating", "married"],
        "lovers": {"min": 1},
        "flags": ["-open_relationship"],
    },
    "title": "A Strange Smell",
    "description": (
        "{partner} sniffs your coat. Then sniffs it again.\n\n"
        "'That's not your perfume,' they say. 'And that's not my hair on your collar. "
        "It's a sort of… {lover} colour.'"
    ),
    "options": [
        {
            "label": "Blame the bus",
            "conduct": "shifty",
            "description": "Buses are full of strangers and their hair.",
            "critical_success": "You deliver a ten-minute lecture on the hygiene of public transport. {partner} is so grossed out they wash the coat and forget the question.",
            "success": "{partner} accepts the bus. They start driving you to work, though.",
            "mild_success": "{partner} half believes you. They sniff your coat every evening now.",
            "mild_failure": "{partner} asks which bus. You give the number of a bus that doesn't exist.",
            "failure": "{partner} checks the bus timetable. You don't take the bus. You've never taken the bus.",
            "critical_failure": "{lover} is on the bus with you the next day. So is {partner}.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "success": "{partner} accepts the bus. They start driving you everywhere, though.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+L", "happiness": "-M"},
        },
        {
            "label": "Confess and suggest an open relationship",
            "description": "Honesty! Of a sort.",
            "critical_success": "After a long, strange talk, {partner} says yes, and admits they've had their eye on the postman. Everyone is oddly happy.",
            "success": "{partner} is shocked, then thoughtful, then agrees, with rules. There's a whiteboard now.",
            "mild_success": "{partner} agrees to 'try it'. They don't look thrilled, but they're still here.",
            "mild_failure": "{partner} says no, and that you're sleeping on the sofa, and that {lover} has to go.",
            "failure": "{partner} says no, very loudly, and gives {lover} a piece of their mind on the phone. {lover} is gone.",
            "critical_failure": "{partner} says no, then calls {lover}, then they go out for drinks together to compare notes. {lover} is gone, and now they're friends with your partner.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": 25, "happiness": "-M"},
            "sets": {"flags": ["open_relationship"]},
            "failure_sets": {"lovers": "-1"},
            "critical_failure_effects": {"happiness": -30},
        },
        {
            "label": "Buy {partner} flowers. Lots of flowers",
            "description": "Distract with petals.",
            "critical_success": "The flowers are so beautiful that {partner} cries happy tears and forgets all about the coat.",
            "success": "{partner} is touched. The coat goes to the dry cleaner's and the matter is closed.",
            "mild_success": "{partner} likes the flowers. They also look at the receipt, carefully.",
            "mild_failure": "'Guilty flowers,' says {partner}. They know about guilty flowers.",
            "failure": "The flowers came from the shop where {lover} works. {lover} put a note in them.",
            "critical_failure": "{partner} is allergic. They spend the night sneezing and suspecting you.",
            "checks": {"money": 1},
            "effects": {"happiness": "+S", "stress": "-S", "money": "-S"},
            "failure_effects": {"stress": 20},
        },
    ],
}
