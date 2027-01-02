# The Museum Fundraising Quiz

EVENT = {
    "id": "mus_quiz_night",
    "stages": [
        "adult",
        "senior",
    ],
    "title": "The Museum Fundraising Quiz",
    "description": "The roof is leaking onto the very old exhibits from the Iron Age, so the museum is holding a quiz night in the entrance hall, with warm wine and a prize draw.",
    "options": [
        {
            "label": "Join a team",
            "description": "Brains for the roof.",
            "critical_success": "You know the year the canal froze. The room rises. Your team wins the hamper and gives it back to the roof.",
            "success": "A respectable second place and a jar of chutney.",
            "mild_success": "Mid-table. You were right about one river.",
            "mild_failure": "Your team turns on you over the capital of somewhere.",
            "failure": "You shout an answer before the question ends. It was the next round's.",
            "critical_failure": "You're caught looking it up under the table, beside an actual Roman.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "social": "+M",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_maureen_keith_cake",
                                "option": "eat_both_at_once",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Maureen and Keith both want you, so you sit between their tables and help both to a respectable second.",
                    "mild_failure": "Maureen's table and Keith's table each say you gave the other one the answer.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "time_pub_quiz_1987",
                                "option": "answer_using_your_knowledge_of_the_future",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "A respectable second. You've done this quiz circuit before, some of it decades ago.",
                    "failure": "You shout an answer that won't be true until next year.",
                },
            ],
        },
        {
            "label": "Run the prize draw",
            "key": "run_the_tombola",
            "description": "Every ticket a winner, nearly.",
            "critical_success": "The tombola raises enough for the whole roof. There's talk of a plaque.",
            "success": "Brisk trade. The bath salts find a home.",
            "mild_success": "You sell some tickets, mostly to yourself.",
            "mild_failure": "One man wins four times and nobody believes it's honest.",
            "failure": "The drum flies open and tickets fill the Bronze Age.",
            "critical_failure": "The money in your box is less than it should be, and you make up the difference yourself.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "money_lost": {
                "critical_failure": -70,
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
            "critical_failure_effects": {"social": -20},
        },
        {
            "label": "Make a generous donation",
            "description": "Skip the quiz, keep the roof.",
            "critical_success": "Somebody unknown gives the same amount as you, and both your names go above the door.",
            "success": "The curator clasps your hands. The Iron Age is dry at last.",
            "mild_success": "It buys some of a bucket.",
            "mild_failure": "They thank the wrong person in the speeches.",
            "failure": "The money is spent on a second mermaid.",
            "critical_failure": "Your envelope goes into the tombola drum and somebody wins it.",
            "effects": {
                "money": "-S",
                "happiness": "+M",
            },
            "sets": {
                "rep": {
                    "council": "+1",
                },
            },
        },
        {
            "label": "Get the Quizzly Bears back together",
            "description": "Never beaten since your first week at university. Almost.",
            "conditions": {
                "happened": [
                    {"event": "college_quiz_final", "option": "play_it_straight", "outcome": "win"}
                ]
            },
            "critical_success": "The Quizzly Bears sweep every round. The museum names a bucket after the team.",
            "success": "The old team still has it. A hamper, and a dry Iron Age.",
            "mild_success": "Two of you turn up. It's enough for third.",
            "mild_failure": "You argue about who got the cheese question in the final.",
            "failure": "The Bears have forgotten everything, including each other's names.",
            "critical_failure": "The Bears come last, to a table of one.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+M"},
        },
    ],
}
