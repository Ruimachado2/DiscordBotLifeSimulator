# The Sock Matcher

EVENT = {
    "id": "invent_sock_matcher",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Sock Matcher",
    "description": (
        "After years of drawers full of odd socks, you've built a machine that pairs them. It "
        "has a hopper, two brushes and an old hairdryer for reasons you no longer remember.\n\n"
        "You feed in a bin bag of single socks. The machine hums and one sock comes out the "
        "other end, looking smug."
    ),
    "options": [
        {
            "label": "Run the full load",
            "description": "Every odd sock you own. Let it think.",
            "critical_success": "It matches every sock, including three you lost in 2014 and one that isn't yours. You never need to buy socks again.",
            "success": "Eighteen matched pairs. Your drawer has never looked so good, and your feet are warm and smug.",
            "mild_success": "It matches most of them, though some pairs are suspiciously not the same colour. 'Close enough' becomes your motto.",
            "mild_failure": "It matches a sock with a glove and says 'close enough' on its little screen.",
            "failure": "The machine swallows eleven socks and produces a single, very tight scarf.",
            "critical_failure": "The hairdryer catches. You dash back for the one matching pair, and the whole washing pile goes up with you in the middle of it. The socks are never matched again.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"money": "-S"},
            "deadly": "Lost in the great sock fire",
        },
        {
            "label": "Patent it",
            "description": "The world is full of odd socks. It's a gold mine.",
            "critical_success": "A major sock firm buys the idea outright and sends you three hundred matching socks as a thank you.",
            "success": "A patent lawyer says 'ooh' in the right tone and the application goes through. Money, eventually.",
            "mild_success": "The patent office accepts the form and asks for the fee. The idea is yours, anyway.",
            "mild_failure": "Someone else patented 'a machine that pairs things' in 1974. It's a very broad patent.",
            "failure": "You spend a month on forms and the patent clerk sends back a reply: 'No, but good socks.'",
            "critical_failure": "The form is stamped 'RIDICULOUS' by someone who doesn't need to be asked twice. You pay the fee anyway.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "intelligence": "+XS"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Take it to a school fair",
            "description": "Let the children have a go.",
            "critical_success": "The children adore it and name it 'Sir Socks'. The headteacher gives you a certificate and a lemonade.",
            "success": "A hit. The children queue to feed it socks and one boy makes a speech about footwear.",
            "mild_success": "It's popular for twenty minutes, then a child puts a banana in it. Still, a nice day.",
            "mild_failure": "A child asks where the missing socks go. You do not have a good answer and they tell all the parents.",
            "failure": "The machine eats a teacher's sock, while she is wearing it. There's a form to fill in.",
            "critical_failure": "The machine reveals a sock it knows is not matched to anything. Everyone stares at it for a long time.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Put it in the shed and wear sandals",
            "description": "Some problems are solved by giving up.",
            "critical_success": "You discover sandals are brilliant. Your toes are free and nobody can complain at all.",
            "success": "Comfortable, cool, and no matching needed. You wonder why you did not think of it years ago.",
            "mild_success": "Comfy enough, but your toes are cold and a man in the post office stares at them.",
            "mild_failure": "It rains for a week. Your sandals are squelchy. The machine, in the shed, is judging.",
            "failure": "You step in something and have to explain it to the whole bus.",
            "critical_failure": "Frost arrives early. You lose a toenail, your dignity and a lot of sleep.",
            "checks": {"health": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": "-XS"},
            "critical_failure_effects": {"health": -25},
        },
    ],
}
