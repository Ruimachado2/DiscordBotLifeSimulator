# The Check-In Screen

EVENT = {
    "id": "wait_self_check_in",
    "title": "The Check-In Screen",
    "description": "A screen has replaced the receptionist. It wants your date of birth, and the list of years ends before the year you were born.",
    "options": [
        {
            "label": "Tap it firmly",
            "description": "Show it who's in charge.",
            "critical_success": "It gives in, checks you in first and prints a voucher for the café by mistake.",
            "success": "Accepted. You're on the list.",
            "mild_success": "It takes your month but not your year.",
            "mild_failure": "It asks you to start again.",
            "failure": "It freezes and you're blamed by the queue.",
            "critical_failure": "The screen goes black, the whole surgery stops and there's a bill for the glass.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "checks": {
                "stress": -1,
            },
        },
        {
            "label": "Help the person behind first",
            "description": "They look lost.",
            "critical_success": "It's a delighted stranger who insists on sharing the money they've just won in a raffle.",
            "success": "You both get checked in and leave as friends.",
            "mild_success": "You manage theirs, not yours.",
            "mild_failure": "You check them in as yourself.",
            "failure": "You check them in for your appointment, and they take it.",
            "critical_failure": "You hand their private details to the whole room by reading aloud.",
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "conduct": "kind",
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Say you're a hundred and three",
            "description": "It's the only year you can choose.",
            "critical_success": "You're rushed through, given tea and sent home with a birthday voucher.",
            "success": "Seen at once, with great respect.",
            "mild_success": "Seen quickly, with some doubts.",
            "mild_failure": "A nurse asks you to prove it.",
            "failure": "They send for a second nurse and a form.",
            "critical_failure": "The mayor arrives with flowers and there's no way out.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": 20,
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "conduct": "shifty",
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Sit down and wait to be noticed",
            "description": "Someone will.",
            "critical_success": "You're spotted, apologised to and offered compensation before you've warmed the chair.",
            "success": "A real person turns up within minutes.",
            "mild_success": "A half hour of peace.",
            "mild_failure": "You're noticed as they lock up.",
            "failure": "You miss the slot altogether.",
            "critical_failure": "You're marked as 'did not attend' while sitting there.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": 20,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
