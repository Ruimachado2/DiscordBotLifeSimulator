# Something on the kitchen floor.

EVENT = {
    "id": "small_wet_sock",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "weight": 1.5,
    "title": "Squelch",
    "description": "You've stepped in something in the kitchen, in your socks. Nobody has spilt anything.",
    "options": [
        {
            "label": "Investigate",
            "description": "On your knees.",
            "critical_failure": "You follow it to the pipe, which chooses that moment to go.",
            "failure": "You find a second puddle with the other sock.",
            "mild_failure": "You never find the source. It waits.",
            "mild_success": "A leaky ice cube tray. Case closed.",
            "success": "You find it, fix it and mop.",
            "critical_success": "You find it, and also your lost ring.",
            "effects": {
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Keep the sock on and carry on",
            "description": "It'll dry.",
            "critical_failure": "By evening you have a cold and one very strange foot.",
            "failure": "It does not dry. It gets colder.",
            "mild_failure": "You leave damp footprints all day.",
            "mild_success": "It's dry by teatime, and stiff.",
            "success": "You forget all about it.",
            "critical_success": "You start a fashion. Everyone wants one wet sock.",
            "effects": {
                "happiness": "+XS",
            },
            "difficulty": "hard",
            "failure_effects": {
                "health": "-XS",
                "happiness": -15,
            },
        },
        {
            "label": "Burn the socks",
            "description": "Never again.",
            "critical_failure_effects": {"social": -20, "stress": 20},
            "critical_failure": "The smoke alarm, the neighbours and a fire engine, for one sock.",
            "failure": "Wet socks don't burn. They smoulder and stink.",
            "mild_failure": "Your other foot feels left out all day.",
            "mild_success": "Gone, and you feel oddly free.",
            "success": "A clean pair, and a new person in them.",
            "critical_success": "Liberated, you go barefoot and find a coin with your toes.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "money_gained": {
                "critical_success": "+XS",
            },
        },
    ],
}
