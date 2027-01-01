# For owners of the Phoenix Amulet (engine/phoenix_amulet.py): it can tell when death is near.

EVENT = {
    "id": "phoenix_humming",
    "title": "The Amulet Is Humming",
    "description": (
        "At three in the morning the amulet starts to hum. Not a nice hum: the hum of "
        "a fridge that knows something. It gets louder when you point it at the "
        "kitchen, and very loud indeed near the old boiler.\n\n"
        "It has never done this before. It has also never needed to."
    ),
    "weight": 0.4,
    "conditions": {"flags": ["item_phoenix_amulet"]},
    "options": [
        {
            "label": "Follow the hum",
            "description": "Wave it about like a metal detector. Find what's wrong.",
            "critical_success": "The amulet leads you to a gas leak, a loose stair rod and a jar of very old mayonnaise. You fix all three. You feel invincible, in a careful way.",
            "success": "The amulet leads you to a dodgy plug behind the boiler. You switch it off and the hum stops. Well done.",
            "mild_success": "You find a frayed wire and tape it up. The hum goes quieter. That'll do for now.",
            "mild_failure": "You follow the hum into the cupboard under the stairs and bang your head on the meter.",
            "failure": "The hum leads you to the top of the stairs, and then down them, quickly.",
            "critical_failure": "You find the problem by touching it. It was the boiler. Your eyebrows are gone, and you're not too good yourself.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"health": "-M"},
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Call a professional",
            "description": "A gas engineer, not a priest. Probably.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_fixer_singing_boiler",
                                "outcome": "win",
                                "option": "keep_the_singing",
                            },
                        ],
                    },
                    "success": "The engineer finds a cracked pipe behind the singing boiler, which complains in a deep bass throughout. Fixed.",
                },
            ],
            "critical_success": "The engineer finds a leak that would have been very bad news, shakes your hand, and gives you a discount for 'having good instincts'.",
            "success": "The engineer finds a cracked pipe and fixes it. He asks how you knew. You say 'a hunch'. The amulet hums smugly.",
            "mild_success": "The engineer tightens something and charges you for it. The hum stops, so fair enough.",
            "mild_failure": "The engineer finds nothing and charges you a call-out fee. The amulet keeps humming.",
            "failure": "The engineer hears the amulet, goes pale, and leaves without fixing anything. Still charges you.",
            "critical_failure": "The engineer tries to buy the amulet off you, then reports you to the gas board when you say no.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "health": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Hum back at it",
            "description": "Maybe it's lonely. Find the harmony.",
            "critical_success": "You hit the perfect note. The amulet goes warm, the boiler sighs, and somehow everything in the house works better. Even the telly.",
            "success": "You and the amulet hum in harmony until it calms down. It's oddly soothing.",
            "mild_success": "You hum a bit off-key, but the amulet seems to appreciate the effort.",
            "mild_failure": "The neighbour bangs on the wall. The amulet hums louder, as if to make a point, and shakes a vase to bits.",
            "failure": "You hum the wrong note and every glass in the kitchen cracks.",
            "critical_failure": "You hum so badly the amulet stops humming out of embarrassment, and the boiler goes bang anyway.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "money": "-S"},
            "standing": {"mild_failure": {"neighbours": "-1"}},
            "critical_failure_effects": {"health": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "school_detention_choir", "option": "take_the_high_part"}
                        ]
                    },
                    "success": "You take the high part, as you did in detention. The amulet takes the low one and calms right down.",
                    "mild_success": "It remembers no detention songs, but it's willing to learn.",
                    "failure": "You go for the old high note and every glass in the kitchen cracks.",
                }
            ],
        },
        {
            "label": "Put it in the freezer and go back to bed",
            "description": "Whatever it is, it can wait till morning.",
            "critical_success": "The cold calms the amulet down, and in the morning the boiler has fixed itself out of fear. You slept brilliantly.",
            "success": "The freezer muffles it nicely. You sleep, and nothing explodes.",
            "mild_success": "You sleep, mostly. The peas are humming now.",
            "mild_failure": "You lie awake listening to the freezer hum, while everything inside quietly thaws.",
            "failure": "You sleep through the boiler making a terrible noise, and wake up to a cold, wet kitchen.",
            "critical_failure": "In the morning the freezer is defrosted, the boiler is dead and the amulet is warm and humming 'I told you so'.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "health": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
        },
        {
            "label": "Ask Big Sue to have a listen",
            "description": "If it hums, she can thump it.",
            "conditions": {
                "cast": {
                    "fixer": "met",
                },
            },
            "critical_success": "Big Sue thumps the wall once. The hum turns into a lovely chord, the boiler is better than new and she won't take a penny.",
            "success": "She finds the fault by ear, mends it and tells the amulet to hush. It does.",
            "mild_success": "She mends something. The amulet hums a bit less.",
            "mild_failure": "She mends the amulet's hum into a whistle.",
            "failure": "She fixes the wrong thing, very thoroughly.",
            "critical_failure": "She thumps the amulet. It thumps back, through the boiler, and you pay for the boiler.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "fixer": "+1",
                },
            },
        },
    ],
}
