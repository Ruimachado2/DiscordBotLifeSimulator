# Finals Week

EVENT = {
    "id": "finals_week",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "Final Exams",
    "description": (
        "Three exams in two days. You've been to about half the "
        "lectures, the library is packed, and the coffee machine is "
        "broken.\n\n"
        "How do you survive?"
    ),
    "options": [
        {
            "label": "Study all night",
            "key": "pull_all_nighters",
            "description": "Sleep is for after the exams.",
            "critical_success": "You get top marks in all three, spot a mistake in one of the exam papers and get a thank-you letter from the department.",
            "success": "Full of energy drinks, you somehow get top marks in all three.",
            "mild_success": "You pass all three, but you wrote your name as 'Energy Drink' on the last one and have to explain.",
            "mild_failure": "You stay awake for two exams, then nod off in the third and wake up drooling on question four.",
            "failure": "You fall asleep in the middle of your second exam.",
            "critical_failure": "You fall asleep in the first exam, sleepwalk through the second and answer the third in a language you made up.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"intelligence": "+L", "academics": "+L", "health": "-M", "stress": "+M"},
            "failure_effects": {"academics": "-M", "stress": "+S"},
            "critical_failure_effects": {"health": -20, "stress": "=100"},
        },
        {
            "label": "Make a study schedule",
            "description": "Plan every hour and stick to it.",
            "critical_success": "The schedule is flawless. You finish revising early, sleep eight hours a night and walk out of every exam smiling.",
            "success": "Your schedule works perfectly. You walk into each exam calm and ready.",
            "mild_success": "The schedule works for two exams. For the third you're living in the 'emergency revision' column.",
            "mild_failure": "The schedule falls apart on day one when you realise you've booked two exams at the same time.",
            "failure": "You spend so long colouring the plan that there's no time left to study.",
            "critical_failure": "You spend the whole week putting your plan in plastic and colouring the plastic. You study nothing.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "academics": "+M", "stress": "+XS"},
            "failure_effects": {"academics": "-M", "stress": "+S"},
        },
        {
            "label": "Join a study group",
            "description": "Divide the material and teach each other.",
            "critical_success": "Your group becomes legendary. You all top the class and the professor asks to borrow your notes.",
            "success": "Explaining topics to others makes everything click.",
            "mild_success": "The group helps, though one member spends every session talking about their cat. You still learn most of it.",
            "mild_failure": "The group covers half the topics, and you get the half that doesn't come up.",
            "failure": "Half the group didn't do their part. You're all equally lost.",
            "critical_failure": "The group spends every session ordering pizza. You learn everyone's favourite topping and nothing else.",
            "conditions": {"social": {"min": 35}},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"intelligence": "+M", "academics": "+S", "social": "+S"},
            "failure_effects": {"academics": "-M", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} turns up with flashcards and snacks and explains the hard bit until it clicks.",
                    "failure": "It's mostly you and {friend}, talking about anything else until the exam.",
                    "mild_success": "{friend} gets you through the parts you'd both heard of.",
                },
            ],
        },
        {
            "label": "Drop the hardest class",
            "description": "Give up on it before it gets worse.",
            "critical_success": "With the hardest class gone, you top the other two and finally sleep. Best decision you've made all term.",
            "success": "With one exam gone, you do well in the other two.",
            "mild_success": "You do fine in the other two, but it turns out you must pass the class you left. That's next year's problem.",
            "mild_failure": "You lose the fees, and the other two exams are harder than expected. You scrape through one of them.",
            "failure": "You lose your fees for the class and still struggle with the rest.",
            "critical_failure": "You drop the wrong class by mistake. The hardest one is still on, and you've lost the fees for your easiest.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "intelligence": "-XS", "academics": "-S", "money": "-XS"},
        },
        {
            "label": "Ask Professor Ashworth-Pye for the old papers",
            "description": "He set every one since 1868.",
            "conditions": {
                "happened": [
                    {
                        "event": "college_ghost_lecturer",
                        "option": "go_to_his_midnight_office_hours",
                        "outcome": "win",
                    }
                ],
                "not_happened": [
                    {
                        "event": "college_ghost_lecturer",
                        "option": "help_him_move_on",
                        "outcome": "win",
                    }
                ],
            },
            "critical_success": "He hands over a century of papers and then, warmly, the answers to this year's. You're a legend. He is delighted to have company.",
            "success": "He looks through a cold drawer. The questions haven't changed much in over a hundred years, and you pass easily.",
            "mild_success": "Some of the papers are about steam engines. The others help.",
            "mild_failure": "He talks about 1891 until dawn.",
            "failure": "You revise from the 1874 paper. Science has moved on.",
            "critical_failure": "The papers turn to mist in the exam hall, along with your notes.",
            "checks": {"intelligence": 1},
            "effects": {"academics": "+M", "stress": "-S"},
            "failure_effects": {"academics": "-S", "stress": "+M"},
        },
    ],
}
