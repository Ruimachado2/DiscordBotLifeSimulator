# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_relationship_gift_receipt [relationships/after_relationship_gift_receipt.py]: say_nothing_wear_the_jumper on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Gift Receipt

EVENT = {
    "id": "relationship_gift_receipt",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Gift Receipt",
    "description": (
        "While looking for the Sellotape, you find a small envelope in the "
        "drawer. It's a gift receipt, for the jumper {partner} gave you last "
        "birthday. The one with the reindeer on it, whose nose lights up.\n\n"
        "It is dated. It is for an exchange. And it has a little pencil "
        "note on the back that says 'maybe too much?'"
    ),
    "options": [
        {
            "label": "Say nothing, wear the jumper",
            "description": "Love is wearing the reindeer.",
            "critical_success": "{partner} sees you in it and gets teary, and says it's the nicest thing anyone has done in a jumper.",
            "success": "You wear it to dinner and {partner} glows with quiet pride.",
            "mild_success": "You wear it, and {partner} smiles, and nobody mentions the nose.",
            "mild_failure": "It is a very warm jumper, and you are sat next to a very warm radiator. The nose will not switch off.",
            "failure": "{partner} notices a pencil mark on the receipt in your hand, and the room goes very quiet.",
            "critical_failure": "You are spotted on the high street, in a reindeer jumper, nose flashing, by everyone you know.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Confess and laugh about it",
            "conduct": "honest",
            "description": "You found the receipt. You're curious.",
            "critical_success": "{partner} admits to being unsure of the whole thing, and you laugh for ten minutes, then keep the jumper.",
            "success": "It becomes a funny story you tell for years, with sound effects.",
            "mild_success": "You both laugh, a bit awkwardly, then go for a cup of tea.",
            "mild_failure": "{partner} is a little hurt that you went through a drawer.",
            "failure": "You hadn't realised it was a small matter, and now it's a medium one.",
            "critical_failure": "{partner} sulks for an hour and then asks why you were in the drawer anyway.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rel_forgotten_anniversary",
                                "option": "present_the_banana_with_confidence",
                                "outcome": "success",
                                "within_days": 40,
                            }
                        ]
                    },
                    "success": "'You gave me a banana,' says {partner}, 'and I framed it. I can't complain about a jumper.' You laugh until you both need a sit down.",
                    "critical_success": "{partner} takes the framed banana off the wall and tapes the gift receipt to the back. 'Now we're even,' they say. It's perfect.",
                    "failure": "'I framed your banana,' says {partner}, very quietly. 'I framed it.' The jumper suddenly matters a great deal.",
                }
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Quietly return the jumper and swap it",
            "description": "Take the receipt, choose something nicer.",
            "critical_success": "You pick a lovely scarf, and {partner} says it's exactly what they would have chosen.",
            "success": "You find something you'll actually wear, and nobody is any the wiser.",
            "mild_success": "You swap it for a nice pair of socks. It's something.",
            "mild_failure": "The receipt has expired, and the shop gives you a voucher for a candle.",
            "failure": "The assistant recognises {partner}'s handwriting and is delighted by the secret.",
            "critical_failure": "The assistant holds up the jumper and announces to the shop that it is 'very festive'.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
            "money_gained": {"mild_failure": "+XS"},
        },
        {
            "label": "Return the favour with a worse gift",
            "conduct": "selfish",
            "description": "Make a point. A small, silly point.",
            "critical_success": "You give {partner} a pair of enormous slippers shaped like fish, and they love them so much they wear them to bed.",
            "success": "{partner} laughs at the gift, then wears it, and you are even.",
            "mild_success": "It's a strange gift, but {partner} takes it well.",
            "mild_failure": "{partner} politely puts it in the drawer where the receipt lives.",
            "failure": "{partner} doesn't realise it's a joke, and is quite moved. It's awkward.",
            "critical_failure": "{partner} says 'did you get this from a petrol station?' and you have to say yes.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
    ],
}
