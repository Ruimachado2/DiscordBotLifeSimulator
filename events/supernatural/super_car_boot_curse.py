# The Cursed Car Boot Bargain

EVENT = {
    "id": "super_car_boot_curse",
    "title": "The Cursed Car Boot Bargain",
    "description": (
        "At a car boot sale you buy a porcelain clown for 50p. The seller, "
        'a very old woman, takes the coin, whispers "no refunds, no '
        'returns, no escape" and drives off at a frankly alarming speed.\n\n'
        "Since then, every time you put the clown in the bin, it is back on "
        "your mantelpiece the next morning. Wearing a different hat."
    ),
    "options": [
        {
            "label": "Sell it at the next car boot",
            "description": "Pass the curse on. Ethically questionable.",
            "critical_success": "A collector pays £20 for the clown and thanks you for the bargain. You feel like a tycoon as it waves goodbye from the back of a van.",
            "success": "A man buys it for £2, making you a 300% profit. You feel a little guilty, but mostly you feel like a business genius.",
            "mild_success": "You sell it for £1. A tiny profit, and you spend the whole drive home checking the rear-view mirror.",
            "mild_failure": "Nobody buys it, but someone swaps it for a mug. The clown is back on your mantelpiece by morning, wearing the mug.",
            "failure": "You sell it, drive home, and find it already sitting in your passenger seat with its seatbelt on. It has also acquired a tiny receipt for your £2.",
            "critical_failure": "You sell it, and the buyer sells it straight back to you for £5. You don't remember agreeing. The clown's new hat says 'SUCKER'.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "+XS", "stress": "-M"},
        },
        {
            "label": "Hire an exorcist",
            "description": "Found one on a lamppost flyer.",
            "critical_success": "The exorcist banishes the curse in five minutes, then fixes your dripping tap for free. The clown is now just an ugly ornament.",
            "success": "The exorcist waves a feather duster, chants for an hour and the clown cracks clean in half. The hats stop appearing. You are free.",
            "mild_success": "The exorcism works, but one of the clown's hats stays behind. It's just a hat now. It floats near the ceiling.",
            "mild_failure": "The exorcist gets halfway through before needing a lie-down. The clown is quieter, but still in a new hat every morning.",
            "failure": "The exorcist takes one look at the clown, screams, and leaves through your window without opening it. You still have to pay his call-out fee. And the window fee.",
            "critical_failure": "The exorcist is possessed by the clown. He now sits on your mantelpiece wearing the hats and charging you by the hour.",
            "checks": {"money": 1, "stress": -1},
            "effects": {"stress": "-L", "health": "+S", "money": "-M"},
        },
        {
            "label": "Befriend the clown",
            "description": "If you can't beat it, give it a name.",
            "critical_success": "Mr Biscuits is a delight. It scares off burglars, finds your keys and wins you the pub quiz by whispering answers. Best 50p ever spent.",
            "success": "You name it Mr Biscuits and start leaving it a cup of tea. In return it scares off burglars and occasionally finds your lost keys. Best 50p you ever spent.",
            "mild_success": "Mr Biscuits tolerates you. It doesn't find your keys, but it has stopped hiding them, which counts as progress.",
            "mild_failure": "Mr Biscuits accepts the tea but not the friendship. It drinks the tea and stares at you for a full hour.",
            "failure": "Mr Biscuits does not want friendship. Mr Biscuits wants the good armchair. You now sit on the floor in your own home while the clown watches the telly.",
            "critical_failure": "Mr Biscuits treats your friendship as a contract. It now has your bed, your slippers and the remote. You sleep in the bath.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
        },
        {
            "label": "Read the small print",
            "description": "There's a label on its bottom.",
            "critical_success": "The label reads 'Curse void if owner says please and thank you'. You say both, and the clown leaves you a cream tea for two and a winning raffle ticket.",
            "success": 'The label reads "Curse void if owner says please". You say please. The clown politely evaporates, leaving behind a voucher for a free cream tea.',
            "mild_success": "The label says the curse ends after one more full moon. You only have to put up with the hats for another three weeks.",
            "mild_failure": "The label is just a price sticker: 49p. The clown sniggers. You feel cheated out of a penny and still haunted.",
            "failure": "The label is written in an ancient language. You try reading it aloud and accidentally summon three more clowns. They're all wearing your hats.",
            "critical_failure": "You read the label aloud and the curse transfers to you. Every morning you wake up on the mantelpiece, wearing a different hat.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "-M", "happiness": "+S"},
        },
    ],
}
