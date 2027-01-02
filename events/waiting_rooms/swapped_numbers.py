# Two Number Nineteens

EVENT = {
    "id": "wait_two_nineteens",
    "title": "Two Number Nineteens",
    "description": "The board says nineteen. You hold nineteen. So does a determined woman with a shopping trolley, and she is already standing up.",
    "options": [
        {
            "label": "Stand your ground",
            "description": "It's your nineteen.",
            "critical_success": "Yours is proved genuine, the room cheers and you're seen at once with an apology and your bus fare back.",
            "success": "You get there first and keep your place.",
            "mild_success": "You compromise and go in together.",
            "mild_failure": "She simply pushes straight past you.",
            "failure": "You're run over by the trolley.",
            "critical_failure": "Your ticket is from last Tuesday, and you shout about it before you notice.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": -15,
                "stress": 20,
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "conduct": "selfish",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
        },
        {
            "label": "Let her go first",
            "description": "Manners.",
            "critical_success": "She comes out beaming, says she'll never forget it and makes you take a box of chocolates and a banknote.",
            "success": "She thanks you warmly and you're next.",
            "mild_success": "You're next, after a tea break.",
            "mild_failure": "The board jumps to twenty-six.",
            "failure": "You're sent back to the start.",
            "critical_failure": "She takes so long that they close, and you have to come again.",
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "conduct": "kind",
        },
        {
            "label": "Examine both tickets",
            "description": "Like a detective.",
            "critical_success": "You expose a fault in the machine and the manager pays you to keep quiet about it.",
            "success": "Hers is upside down. It's sixty-one.",
            "mild_success": "They look identical, and you toss a coin.",
            "mild_failure": "You mix them up.",
            "failure": "You tear hers by accident.",
            "critical_failure": "You accuse her of forgery, and she turns out to be the manager's mum.",
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "social": "-M",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Take a new ticket",
            "description": "Don't argue.",
            "critical_success": "The new ticket says one. Nobody can explain it and nobody tries.",
            "success": "A short, calm wait.",
            "mild_success": "It's a longish wait with a good chair.",
            "mild_failure": "It's number eighty.",
            "failure": "There are no tickets left.",
            "critical_failure": "The machine gives you nineteen again.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "difficulty": "easy",
        },
    ],
}
