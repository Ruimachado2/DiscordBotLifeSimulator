# The Scooter Showroom

EVENT = {
    "id": "twilight_scooter_trial",
    "stages": [
        "senior",
    ],
    "title": "The Scooter Showroom",
    "description": "The mobility shop has a new scooter in the window: cherry red, with a horn, a basket and a top speed that the salesman only says very quietly. Test drives are free.",
    "options": [
        {
            "label": "Take it for a spin",
            "description": "Round the block. Probably.",
            "critical_success": "You drive like a champion, the shop takes your photograph and they pay you to put it in the window.",
            "success": "A glorious ten minutes. The wind is in your hair and the basket is full of dignity.",
            "mild_success": "You get round the block at a slow, proud speed and like it.",
            "mild_failure": "You reverse into the display of walking frames.",
            "failure": "You flatten a neighbour's gnome display and have to pay for a new set.",
            "critical_failure": "You can't find the brake, but you do find the turbo. You leave the end of the pier waving, and the scooter floats rather longer than you do.",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
                "health": -15,
            },
            "money_lost": {
                "failure": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "standing": {
                "failure": {
                    "neighbours": "-1",
                },
            },
            "checks": {
                "fitness": 1,
            },
            "deadly": "Took a mobility scooter off the end of the pier",
        },
        {
            "label": "Argue over the price",
            "key": "haggle_for_it",
            "description": "Just to see.",
            "critical_success": "The salesman is so frightened of you that he gives you the basket and twenty pounds to go away.",
            "success": "You talk him down beautifully and feel sharp all day, without buying a thing.",
            "mild_success": "He offers a free bell, which you accept.",
            "mild_failure": "He explains monthly payments for an hour.",
            "failure": "You agree to a brochure delivery that never stops.",
            "critical_failure": "You accidentally put down a deposit and can't get it back.",
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
        },
        {
            "label": "Race the man next door to the post box",
            "description": "On foot. He has the demonstrator.",
            "critical_success": "You beat a motor vehicle on your own two legs, and the street talks about it for weeks.",
            "success": "You only just win, thanks to a clever short cut through the car park.",
            "mild_success": "A draw, and you both need a sit down.",
            "mild_failure": "He wins, and toots.",
            "failure": "Something goes twang behind your knee.",
            "critical_failure": "You trip over the kerb in front of everyone.",
            "effects": {
                "fitness": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": -20,
                "happiness": -15,
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Just admire it",
            "description": "Through the glass.",
            "critical_success": "The salesman brings you tea and you spend a lovely afternoon discussing baskets.",
            "success": "You have a good long look and walk home feeling lively.",
            "mild_success": "You leave a nose print and a happy sigh.",
            "mild_failure": "It starts to drizzle and you've no hood, unlike the scooter.",
            "failure": "You see the price and need a sit down.",
            "critical_failure": "The alarm goes off while you're leaning on the glass.",
            "effects": {
                "stress": "-S",
                "happiness": "+XS",
            },
            "difficulty": "easy",
        },
    ],
}
