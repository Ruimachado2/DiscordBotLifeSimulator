EVENT = {
    "id": "town_couple_third",
    "title": "Three's a Crowd",
    "description": (
        "{couple_a} and {couple_b} have invited you to the cinema. They have bought three tickets and one bucket of popcorn."
    ),
    "conditions": {"town": {"couple": {"min": 1}}},
    "options": [
        {
            "label": "Go along",
            "description": "It's a free film.",
            "critical_success": "The film is wonderful, you get the whole bucket, and they never notice.",
            "success": "A good film and a nice evening.",
            "mild_success": "A decent film, from between two people holding hands.",
            "mild_failure": "They pass notes across you throughout.",
            "failure": "They have a row in whispers, using you to pass messages.",
            "critical_failure": "They break up and make up twice before the adverts end, very loudly.",
            "checks": {},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Lend them a brolly",
            "description": "Send them off without you.",
            "critical_success": "They're so touched they bring you back a poster and a pie.",
            "success": "They think it's very sweet of you.",
            "mild_success": "They take the brolly and go.",
            "mild_failure": "They think you don't like them.",
            "failure": "The brolly turns inside out and so does their evening.",
            "critical_failure": "The brolly is struck by lightning. Nobody's hurt, but it's the talk of the town.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
