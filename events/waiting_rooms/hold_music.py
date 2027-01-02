# You Are Caller Number Forty

EVENT = {
    "id": "wait_hold_music",
    "title": "You Are Caller Number Forty",
    "description": "You've been on hold so long that you know the tune by heart. A recorded voice says your call is important, in a tone that suggests otherwise.",
    "options": [
        {
            "label": "Hold on",
            "description": "You've come this far.",
            "critical_success": "A real person answers, sorts everything and adds compensation for the wait.",
            "success": "You get through and it's done in two minutes.",
            "mild_success": "You get through to someone who takes a message.",
            "mild_failure": "The line goes dead at number two.",
            "failure": "Your phone dies and takes the whole afternoon with it.",
            "critical_failure": "You're transferred to the back of the queue with a huge call charge.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+L",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {"critical_failure": -130},
            "checks": {
                "stress": -1,
            },
            "critical_failure_effects": {"stress": "=100"},
        },
        {
            "label": "Sing your own harmony",
            "key": "compose_a_descant",
            "description": "Make it your own.",
            "critical_success": "The operator hears you, weeps and signs you up to record the new hold music for a fee.",
            "success": "Your harmony is lovely and the time flies.",
            "mild_success": "It's catchy, mostly for you.",
            "mild_failure": "You can't get the tune out of your head.",
            "failure": "They answer while you're singing very loudly.",
            "critical_failure": "You're still singing it in your sleep a week later, loudly.",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": 20,
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
        },
        {
            "label": "Do the ironing meanwhile",
            "description": "Phone on the shoulder.",
            "critical_success": "The pile is done, your call is answered and you find a note in a trouser pocket.",
            "success": "A very productive hour.",
            "mild_success": "One shirt done, one scorched cuff.",
            "mild_failure": "The phone slips into the washing basket just as they answer.",
            "failure": "You iron a hole in something nice.",
            "critical_failure": "You answer the iron.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "failure": "-S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Hang up and write a letter",
            "description": "The old-fashioned way.",
            "critical_success": "A director replies by hand with a full refund and a hamper voucher.",
            "success": "A polite reply arrives within the week.",
            "mild_success": "You get a printed card.",
            "mild_failure": "The letter comes back.",
            "failure": "They reply asking you to telephone.",
            "critical_failure": "Your letter is mistaken for a complaint about yourself.",
            "effects": {
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
        },
    ],
}
