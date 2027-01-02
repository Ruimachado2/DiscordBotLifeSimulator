# The Birthday Committee

EVENT = {
    "id": "twilight_telegram_rehearsal",
    "stages": [
        "senior",
    ],
    "title": "The Birthday Committee",
    "description": "A committee has formed to plan a 'significant birthday' of yours, some years early, just to be organised. They want to know your wishes about balloons.",
    "options": [
        {
            "label": "Demand a brass band",
            "description": "Nothing less.",
            "critical_success": "The band is booked, rehearses outside your window and is superb.",
            "success": "They agree to a trumpet and a drum, which is plenty.",
            "mild_success": "They promise a recording of a band.",
            "mild_failure": "The only band free is three kazoos.",
            "failure": "The committee resigns in tears.",
            "critical_failure": "The band arrives today, plays for six hours and sends you the bill.",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "social": "-S",
                "stress": 15,
            },
            "money_lost": {
                "critical_failure": "-L",
            },
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Ask for no fuss at all",
            "description": "And mean it.",
            "critical_success": "They respect your wishes completely and hand you the balloon money.",
            "success": "They settle for a quiet tea.",
            "mild_success": "They agree to no fuss, with bunting.",
            "mild_failure": "'No fuss' is written down as 'surprise party'.",
            "failure": "They fuss about the no fuss for weeks.",
            "critical_failure": "They interpret it as a cry for help and visit in shifts.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Take over the committee",
            "description": "Run it properly.",
            "critical_success": "Under your command the plan is so fine that the neighbours ask you to run theirs.",
            "success": "You have the meeting notes, the money and the last word.",
            "mild_success": "You're allowed to choose the napkins.",
            "mild_failure": "The meetings now last three hours.",
            "failure": "The committee falls out, and two rival parties are planned.",
            "critical_failure": "You're voted off your own birthday.",
            "effects": {
                "intelligence": "+S",
                "social": "+M",
            },
            "failure_effects": {
                "social": "-M",
                "stress": "+S",
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Say yes to everything",
            "description": "Easier that way.",
            "critical_success": "It's all so lovely that they throw a practice party this very week.",
            "success": "They're delighted, and you get a practice slice of cake.",
            "mild_success": "You agree to a clown, but not a large one.",
            "mild_failure": "You've agreed to wear a hat.",
            "failure": "You've agreed to make the speeches, the sandwiches and the invitations.",
            "critical_failure": "You've agreed to a parachute jump.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "difficulty": "easy",
        },
    ],
}
