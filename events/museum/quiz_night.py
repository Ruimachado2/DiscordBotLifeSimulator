# The Museum Fundraising Quiz

EVENT = {
    "id": "mus_quiz_night",
    "stages": [
        "adult",
        "senior",
    ],
    "title": "The Museum Fundraising Quiz",
    "description": "The roof leaks onto the Iron Age, so the museum is holding a quiz night in the foyer, with warm wine and a tombola.",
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
        },
        {
            "label": "Run the tombola",
            "description": "Every ticket a winner, nearly.",
            "critical_success": "The tombola raises enough for the whole roof. There's talk of a plaque.",
            "success": "Brisk trade. The bath salts find a home.",
            "mild_success": "You sell some tickets, mostly to yourself.",
            "mild_failure": "One man wins four times and nobody believes it's honest.",
            "failure": "The drum flies open and tickets fill the Bronze Age.",
            "critical_failure": "You're short at the count and make it up from your own pocket.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Make a generous donation",
            "description": "Skip the quiz, keep the roof.",
            "critical_success": "Your donation is matched by a mystery benefactor, and both your names go above the door.",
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
    ],
}
