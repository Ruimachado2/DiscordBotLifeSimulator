# The Student Loan Goblin

EVENT = {
    "id": "college_loan_goblin",
    "stages": ["young_adult"],
    "title": "The Student Loan Goblin",
    "description": (
        "Your student loan hasn't arrived. The helpline sends you to an "
        "office, the office sends you to a basement, and the basement "
        "leads to a bridge over the canal.\n\n"
        "Under the bridge is a goblin with a laptop and a very long queue. "
        "'Name, student number and a riddle,' it says, without looking up."
    ),
    "options": [
        {
            "label": "Answer its riddle",
            "description": "You're at university. You can do a riddle.",
            "critical_success": "You answer it so cleverly the goblin gives you your loan, next year's loan and a small bag of gold for your trouble.",
            "success": "Correct! Your loan is paid in full, with only a tiny goblin processing fee.",
            "mild_success": "Half right. You get half your loan. The rest is 'under review'.",
            "mild_failure": "Wrong answer. Back of the queue, behind a troll who's been here since 2019.",
            "failure": "The goblin adds interest for every wrong answer. You get three wrong.",
            "critical_failure": "The riddle was a trick. You've accidentally signed up for a goblin credit card at 900 percent.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+L", "stress": "-M"},
            "failure_effects": {"money": "-S", "stress": "+M"},
        },
        {
            "label": "Charm the goblin",
            "description": "Ask about its day. Nobody ever asks the goblin about its day.",
            "critical_success": "The goblin bursts into tears, tells you its life story and fast-tracks your loan out of gratitude. You're friends now.",
            "success": "The goblin softens and pushes your form to the top of the pile.",
            "mild_success": "The goblin enjoys the chat but still makes you fill in form 27B.",
            "mild_failure": "The goblin tells you its day was awful, in great detail, for two hours.",
            "failure": "The goblin thinks you're flirting and files a complaint.",
            "critical_failure": "The goblin is so moved it decides to adopt you. You now owe it Sunday visits.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Live on beans until it sorts itself out",
            "description": "Bureaucracy can't beat beans.",
            "critical_success": "You become a bean wizard. You invent eleven bean recipes and start a popular bean cookbook.",
            "success": "A few weeks of beans. The loan arrives eventually and you're fine.",
            "mild_success": "Beans for a month. Your flatmates open the windows a lot.",
            "mild_failure": "You run out of beans before the loan arrives.",
            "failure": "The loan arrives as a cheque made out to 'Bean Person'. The bank won't take it.",
            "critical_failure": "You eat so many beans you become, in a small way, legally a bean.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Fight the goblin for it",
            "description": "It's small. How hard can it be?",
            "critical_success": "You win and the goblin respects strength. You get your loan and its job.",
            "success": "You pin the goblin and it pays up. Grudgingly. With exact change.",
            "mild_success": "A draw. The goblin pays half, out of respect.",
            "mild_failure": "The goblin is surprisingly strong and bites your ankle.",
            "failure": "The goblin knows kung fu. You go home with a black eye and no loan.",
            "critical_failure": "The goblin's whole family comes out from under the bridge. They have spears.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Fought a goblin under a bridge over a student loan",
        },
    ],
}
