# The Cursed Car Boot Bargain

EVENT = {
    "id": "super_car_boot_curse",
    "min_age": 16,
    "max_age": 100,
    "title": "The Cursed Car Boot Bargain",
    "description": (
        "At a car boot sale you buy a porcelain clown for 50p. The seller, "
        "a very old woman, takes the coin, whispers \"no refunds, no "
        "returns, no escape\" and drives off at a frankly alarming speed.\n\n"
        "Since then, every time you put the clown in the bin, it is back on "
        "your mantelpiece the next morning. Wearing a different hat."
    ),
    "options": [
        {
            "label": "Sell it at the next car boot",
            "description": "Pass the curse on. Ethically questionable.",
            "success": "A man buys it for £2, making you a 300% profit. You feel a little guilty, but mostly you feel like a business genius.",
            "failure": "You sell it, drive home, and find it already sitting in your passenger seat with its seatbelt on. It has also acquired a tiny receipt for your £2.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": 6, "stress": -8}
        },
        {
            "label": "Hire an exorcist",
            "description": "Found one on a lamppost flyer.",
            "success": "The exorcist waves a feather duster, chants for an hour and the clown cracks clean in half. The hats stop appearing. You are free.",
            "failure": "The exorcist takes one look at the clown, screams, and leaves through your window without opening it. You still have to pay his call-out fee. And the window fee.",
            "checks": {"money": 1, "stress": -1},
            "effects": {"stress": -10, "health": 5, "money": -15}
        },
        {
            "label": "Befriend the clown",
            "description": "If you can't beat it, give it a name.",
            "success": "You name it Mr Biscuits and start leaving it a cup of tea. In return it scares off burglars and occasionally finds your lost keys. Best 50p you ever spent.",
            "failure": "Mr Biscuits does not want friendship. Mr Biscuits wants the good armchair. You now sit on the floor in your own home while the clown watches the telly.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": 10, "social": 4}
        },
        {
            "label": "Read the small print",
            "description": "There's a label on its bottom.",
            "success": "The label reads \"Curse void if owner says please\". You say please. The clown politely evaporates, leaving behind a voucher for a free cream tea.",
            "failure": "The label is written in an ancient language. You try reading it aloud and accidentally summon three more clowns. They're all wearing your hats.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": 6, "stress": -6, "happiness": 4}
        }
    ]
}
