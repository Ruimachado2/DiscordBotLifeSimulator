# Chilblains

EVENT = {
    "id": "ail_chilblains",
    "title": "Itchy Cold Toes",
    "description": "Your toes have turned red, fat, itchy and sore from the cold. Slippers only make some of them angrier.",
    "options": [
        {
            "label": "Soak them in mustard",
            "description": "A hot foot bath with a kick.",
            "critical_success": "Your toes are restored so splendidly that you take up tiptoeing for pleasure.",
            "success": "Warm, pink and calm by bedtime.",
            "mild_success": "Most toes are happy.",
            "mild_failure": "The water goes cold at once.",
            "failure": "You use far too much mustard and your feet glow for days.",
            "critical_failure": "You scald every toe and can't get a shoe on for a week.",
            "effects": {
                "health": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
            },
        },
        {
            "label": "Knit yourself bed socks",
            "description": "Thick ones.",
            "critical_success": "The socks are so fine that the wool shop orders a dozen pairs from you.",
            "success": "Two snug socks of matching size.",
            "mild_success": "One sock and a sort of mitten.",
            "mild_failure": "You run out of wool at the heel.",
            "failure": "You sit on the needle.",
            "critical_failure": "You unravel a jumper for the wool, and it turns out to be somebody's year of knitting. They want paying.",
            "effects": {
                "happiness": "+M",
                "intelligence": "+XS",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Stamp it out",
            "description": "Get the blood going.",
            "critical_success": "Your stamping turns into a dance that lifts your whole week.",
            "success": "The blood flows and the itch goes.",
            "mild_success": "It helps while you're doing it.",
            "mild_failure": "Somebody bangs on the wall and asks you to stop.",
            "failure": "You stamp on a plug.",
            "critical_failure_effects": {"health": -20},
            "critical_failure": "You go through a floorboard up to the knee.",
            "effects": {
                "fitness": "+M",
            },
            "failure_effects": {
                "health": -20,
            },
            "money_lost": {"critical_failure": -80},
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Toast them by the fire",
            "description": "Very near.",
            "critical_success": "You doze in glorious warmth and wake cured, with a coin in your slipper.",
            "success": "Warm and happy.",
            "mild_success": "They itch a bit more, then less.",
            "mild_failure": "They itch a great deal more.",
            "failure": "Your slipper starts to smoke.",
            "critical_failure": "You nod off and singe both big toes.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "difficulty": "easy",
        },
    ],
}
