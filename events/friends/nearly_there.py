# Ten Minutes Away

EVENT = {
    "id": "friend_nearly_there",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Ten Minutes Away",
    "description": (
        "Your friend has been 'ten minutes away' for an hour and a quarter. The table is booked. The starters are cold. A waiter has begun to put the bread basket behind the counter, out of sight.\n\n"
        "Another text arrives. It says 'nearly there!!!' and nothing else."
    ),
    "options": [
        {
            "label": "Order without them",
            "description": "Your stomach has run out of patience.",
            "critical_success": "You order the best thing on the menu, and your friend arrives just in time for dessert, apologising with a gift. It is a perfect evening.",
            "success": "A delicious meal. The friend turns up for coffee and pays for everyone. A fair trade.",
            "mild_success": "You eat in peace, then your friend arrives, takes your last chip and tells a long story about a bus.",
            "mild_failure": "You order, and the friend arrives with a plus one you were not told about. There is no chair.",
            "failure": "You eat alone and feel like a person in an advert. Your friend arrives for the bill and nothing else.",
            "critical_failure": "You order everything. The friend turns up, orders everything too and then does not have a card.",
            "checks": {"money": 1},
            "effects": {"happiness": "+S", "money": "-S"},
        },
        {
            "label": "Send a scary text",
            "key": "text_a_tracking_threat",
            "description": "You know where they live.",
            "critical_success": "Your text is so scary and so funny that your friend sprints up the street within three minutes, out of breath and lovely.",
            "success": "You send a reply with seven skulls. Your friend arrives in ten minutes, honestly this time.",
            "mild_success": "Your friend replies 'relax' and turns up twenty minutes later. A win, sort of.",
            "mild_failure": "The text goes to the wrong group chat. Your gran replies with a worried face.",
            "failure": "Your friend takes offence and says you are being dramatic. You both text for an hour about being dramatic.",
            "critical_failure": "Your friend turns up and says they were across the road the whole time, watching you read the menu.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "-S"},
        },
        {
            "label": "Wait it out with the bread",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "friend_nearly_there", "option": "wait_it_out_with_the_bread"}
                        ]
                    },
                    "success": "You know this friend. You brought a book this time, and have a perfectly peaceful hour and a half.",
                    "failure": "The same waiter asks if you are all right. He remembers you from last time.",
                }
            ],
            "description": "They will come.",
            "critical_success": "You make friends with the waiter, win a free pudding and your friend arrives to find you both laughing like old friends.",
            "success": "You read a book in the corner and have a perfectly peaceful time. When they arrive, you barely notice.",
            "mild_success": "You wait calmly. The bread comes back. Life is almost fine.",
            "mild_failure": "You have been waiting so long the table next to you has had three courses and left.",
            "failure": "The waiter asks if you are all right. You say 'yes' in a very small voice.",
            "critical_failure": "The restaurant closes around you. You are left with a candle and a saucer of olives.",
            "checks": {"stress": -1},
            "effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Go to meet them halfway",
            "key": "go_to_meet_them_halfway",
            "description": "Set off on foot yourself.",
            "critical_success": "You meet in the middle in a park and decide a chippy dinner is better. It is the best meal of the month, and you share the vinegar.",
            "success": "You find your friend next to a bus stop, a bit lost. You both get a kebab, and it all works out.",
            "mild_success": "You find your friend at a corner shop. They are buying you a gift. It is a sandwich.",
            "mild_failure": "You walk a long way and your friend arrives at the restaurant as you leave. You are on opposite buses.",
            "failure": "You walk for forty minutes and discover your friend had not left home. They are in a dressing gown.",
            "critical_failure": "You walk the wrong way, get lost and end up three towns over. Your friend finds you at a petrol station.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "stress": "+S"},
        },
        {
            "label": "Drive round and collect them",
            "description": "The waiter offers you his car. He wants the table back.",
            "conditions": {"experiences": ["driving"]},
            "critical_success": "You find them, deliver them and get back before the starters warm. Dinner is on them, for ever.",
            "success": "Ten real minutes later you're both at the table. A miracle.",
            "mild_success": "You get them there, in slippers.",
            "mild_failure": "They're not at home. They're at the restaurant. You are not.",
            "failure": "You pass each other on the big road round town, twice.",
            "critical_failure": "You get a parking ticket outside their house while they finish their hair.",
            "checks": {"stress": -1},
            "effects": {"social": "+M", "happiness": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
