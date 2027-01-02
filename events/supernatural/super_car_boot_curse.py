# The Cursed Car Boot Bargain: how the porcelain clown ({clown}, a
# recurring cast member) enters a life. Selling it or a botched exorcism
# makes it a foe, befriending it (or good manners) a friend, and a proper
# exorcism sends it away for good. Its own cards are events/cast/clown_*.py.

EVENT = {
    "id": "super_car_boot_curse",
    "title": "The Cursed Car Boot Bargain",
    "description": (
        "At a car boot sale you buy a porcelain clown for 50p. The seller, "
        'a very old woman, takes the coin, whispers "no refunds, no '
        'returns, no escape" and drives off at a frankly alarming speed. '
        "Painted on its base is a name: {clown}.\n\n"
        "Since then, every time you put {clown} in the bin, it is back on "
        "your mantelpiece the next morning. Wearing a different hat."
    ),
    "conditions": {"cast": {"clown": "unmet"}},
    "options": [
        {
            "label": "Sell it at the next car boot",
            "conduct": "selfish",
            "description": "Give the curse to someone else. Not very nice. It will remember.",
            "critical_success": "A collector pays £20 for {clown} and thanks you for the bargain. You feel like a tycoon as it waves goodbye from the back of a van. It is not a friendly wave.",
            "success": "A man buys {clown} for £2, a 300% profit. As the car pulls away, {clown} turns its head to watch you. Porcelain heads shouldn't turn.",
            "mild_success": "You sell {clown} for £1. A tiny profit, and you spend the whole way home looking over your shoulder. Something tells you this isn't over.",
            "mild_failure": "Nobody buys it, but someone swaps it for a mug. {clown} is back on your mantelpiece by morning, wearing the mug, and looking hurt.",
            "failure": "You sell {clown}, go home, and find it already sitting in your armchair with its feet up. It has also acquired a tiny receipt for your £2.",
            "critical_failure": "You sell {clown}, and the buyer sells it straight back to you for your whole week's shopping money. You don't remember agreeing. Its new hat says 'SUCKER'.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "+XS", "stress": "-M"},
            "sets": {"cast": {"clown": "-2"}},
            "failure_sets": {"cast": {"clown": "-1"}},
            "money_lost": {"critical_failure": -120},
        },
        {
            "label": "Hire an exorcist",
            "description": "Found one on a lamppost flyer.",
            "critical_success": "The exorcist banishes the curse in five minutes, then fixes your dripping tap for free. {clown} is now just an ugly ornament, and you give it to a charity shop.",
            "success": "The exorcist waves a feather duster, chants for an hour and {clown} cracks clean in half. The hats stop appearing. You are free.",
            "mild_success": "The exorcism works, but one of {clown}'s hats stays behind. It's just a hat now. It floats near the ceiling.",
            "mild_failure": "The exorcist gets halfway through before needing a lie-down. {clown} is quieter, but still in a new hat every morning, and now it glares.",
            "failure": "The exorcist takes one look at {clown}, screams, and leaves through your window without opening it. You still pay his call-out fee. And the window fee. {clown} looks very pleased with itself, and very cross with you.",
            "critical_failure": "The exorcist is possessed by {clown}. He now sits on your mantelpiece wearing the hats and charging you by the hour. {clown} will not forget that you tried.",
            "checks": {"money": 1, "stress": -1},
            "effects": {"stress": "-L", "health": "+S", "money": "-M"},
            "sets": {"cast": {"clown": "gone"}},
            "failure_sets": {"cast": {"clown": "-3"}},
        },
        {
            "label": "Befriend the clown",
            "description": "You can't beat it, so make it a cup of tea.",
            "critical_success": "{clown} is a delight. It scares off burglars, finds your keys and wins you the pub quiz by whispering answers. Best 50p ever spent.",
            "success": "You start leaving {clown} a cup of tea. In return it scares off burglars and occasionally finds your lost keys. Best 50p you ever spent.",
            "mild_success": "{clown} tolerates you. It doesn't find your keys, but it has stopped hiding them, which counts as progress.",
            "mild_failure": "{clown} accepts the tea but not the friendship. It drinks the tea and stares at you for a full hour.",
            "failure": "{clown} does not want friendship. {clown} wants the good armchair. You now sit on the floor in your own home while the clown watches the telly.",
            "critical_failure": "{clown} treats your friendship as a contract. It now has your bed, your slippers and the remote. You sleep in the bath.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "sets": {"cast": {"clown": "+2"}},
            "failure_sets": {"cast": {"clown": "-2"}},
        },
        {
            "label": "Read the label",
            "key": "read_the_small_print",
            "description": "There's a label on its bottom.",
            "critical_success": "The label reads 'The curse ends if the owner says please and thank you'. You say both, and {clown} stops haunting you and starts leaving you cream teas instead. It seems to like you.",
            "success": "The label reads 'The curse ends if the owner says please'. You say please. {clown} tips its last hat to you and leaves a voucher for a free cream tea. It approves of manners.",
            "mild_success": "The label just says 'be nice to me'. You try. {clown} only wears one new hat a week now, which feels like a truce.",
            "mild_failure": "The label is just a price sticker: 49p. {clown} laughs at you. You feel cheated out of a penny and still haunted.",
            "failure": "The label is written in an ancient language. You try reading it aloud and accidentally summon three more clowns. They're all wearing your hats, and {clown} is in charge.",
            "critical_failure": "You read the label aloud and the curse transfers to you. Every morning you wake up on the mantelpiece, wearing a different hat, while {clown} sleeps in your bed.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "-M", "happiness": "+S"},
            "sets": {"cast": {"clown": "+1"}},
            "failure_sets": {"cast": {"clown": "-2"}},
            "money_gained": {"success": "+XS"},
            "critical_failure_effects": {"stress": 40, "happiness": -25},
        },
    ],
}
