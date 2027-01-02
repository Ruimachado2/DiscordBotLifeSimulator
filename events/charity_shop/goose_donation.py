# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   thrift_outranked_goose [charity_shop/outranked_goose.py]: open_the_parcel on extreme success (in 2 to 7 days)
# --- End of story links ---

# A Donation from the Geese

EVENT = {
    "id": "thrift_goose_donation",
    "faction": "geese",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "weight": 0.8,
    "title": "A Donation from the Geese",
    "description": "Four geese march into the charity shop in single file and set a parcel on the counter. They wait. It is clear that a receipt is expected.",
    "options": [
        {
            "label": "Write them a proper receipt",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_outranked_goose",
                                "option": "stand_it_down",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "One of these geese has stood to attention on your path before. It tells the others you are all right, and they march out.",
                    "failure": "The geese have heard that you send geese away. They eat the receipt and stay.",
                },
            ],
            "description": "Three copies.",
            "critical_success": "They check it, are happy with it and leave a second parcel full of old silver coins. The geese like you now.",
            "success": "They accept it with a serious honk and march out.",
            "mild_success": "They accept it, after making you redo the date.",
            "mild_failure": "You've spelt 'geese' as 'gooses'. There is a very long silence.",
            "failure": "They eat the receipt and remain.",
            "critical_failure": "They've written down the insult. You can hear forty of them outside.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Open the parcel",
            "description": "See what you're signing for.",
            "critical_success": "It's a medal. They pin it on you, and apparently you now outrank someone.",
            "success": "A handsome, very old teapot. The window has never looked better.",
            "mild_success": "It's a single boot. You thank them again and again.",
            "mild_failure": "It's your own lost glove, with no explanation.",
            "failure": "You tear the wrapping, which was the valuable bit.",
            "critical_failure": "It's an egg. It hatches in your pocket and they accuse you of theft.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "difficulty": "hard",
            "critical_failure_effects": {"stress": 35},
        },
        {
            "label": "Refuse politely",
            "description": "We don't accept gifts from birds.",
            "critical_success": "They respect that you are firm, salute and leave the parcel on the step with your name on it: it's full of coins.",
            "success": "They consider this, nod and take their business elsewhere.",
            "mild_success": "They leave, but one stays to watch you.",
            "mild_failure": "The word 'birds' was a mistake.",
            "failure": "They refuse your refusal and sit on the counter until closing.",
            "critical_failure": "They clear the shop. Then they clear your bag, your pockets and your sandwich.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
