# The Wrong Bag

EVENT = {
    "id": "thrift_wrong_bag",
    "title": "The Wrong Bag",
    "description": "You dropped off a bag of old jumpers at the charity shop. Back home you find the jumpers, which means you handed over your laundry.",
    "options": [
        {
            "label": "Rush back and confess",
            "description": "In your slippers.",
            "critical_success": "The volunteers saved it, washed it and found a tenner in your jeans.",
            "success": "They hand it back with only a little giggling.",
            "mild_success": "You get most of it back.",
            "mild_failure": "Your best underpants are already on a rail.",
            "failure": "It's all been sold except one sock.",
            "critical_failure": "It's in the window on a shop dummy, showing the name label your mum sewed in, and you pay to get it back.",
            "effects": {
                "happiness": "+S",
                "fitness": "+XS",
            },
            "failure_effects": {
                "happiness": "-M",
                "stress": "+S",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "conduct": "honest",
        },
        {
            "label": "Buy it back quietly",
            "description": "Say nothing about it.",
            "critical_success": "The label says one pound for the lot, and there's a collectable mixed in with it, which you sell on.",
            "success": "You pay up and nobody is any the wiser.",
            "mild_success": "You pay for half and leave the rest.",
            "mild_failure": "You're charged a high fashion price for your own shirt.",
            "failure": "You buy the wrong bag, full of a stranger's vests.",
            "critical_failure": "You're outbid for your own dressing gown.",
            "effects": {
                "money": "-S",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "conduct": "shifty",
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Wear the old jumpers",
            "description": "It's a new look.",
            "critical_success": "You're so stylish that someone asks where you shop and buys one off your back.",
            "success": "The mustard one really suits you.",
            "mild_success": "It itches.",
            "mild_failure": "Everyone asks if you're all right.",
            "failure": "You overheat in three layers.",
            "critical_failure": "The jumper unravels in public, to the navel.",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "health": -15,
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Forget about them",
            "key": "write_it_off",
            "description": "They were only clothes.",
            "critical_success": "A week later the shop posts you a cheque: there was a tidy sum in the lining of your old coat.",
            "success": "You feel light and free.",
            "mild_success": "You miss one pair of socks.",
            "mild_failure": "You miss everything, gradually.",
            "failure": "You have to buy new things at once.",
            "critical_failure": "You see a neighbour in your favourite shirt every single day.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "failure": "-M",
            },
            "difficulty": "easy",
        },
    ],
}
