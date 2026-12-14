# A rare way to get the Ankh (data/ankh.py) besides the shop.

EVENT = {
    "id": "ankh_mysterious_stall",
    "title": "The Stall That Wasn't There Yesterday",
    "description": (
        "Between the bakery and the bank there's a market stall you've never seen "
        "before, run by a very old woman in very dark glasses. Everything on it is "
        "covered in dust except one thing: a small golden Ankh on a velvet cushion.\n\n"
        "'It stops you dying,' she says. 'Once. After that, you're on your own.'"
    ),
    "weight": 0.4,
    "conditions": {"flags": ["-item_ankh"]},
    "options": [
        {
            "label": "Haggle for it",
            "description": "Everything has a price. Especially immortality.",
            "critical_success": "She laughs, says she likes you, and lets you have it for almost nothing. The Ankh is yours.",
            "success": "After an hour of haggling you get it for a fair price. The Ankh is yours.",
            "mild_success": "You don't get much off, but the Ankh is yours.",
            "mild_failure": "She won't budge on price, and you can't afford it. She says 'next time' like she knows something.",
            "failure": "She takes offence at your offer and packs up the stall in four seconds flat.",
            "critical_failure": "You haggle so badly you end up buying a dusty spoon for the price of the Ankh. No Ankh.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "-L"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["item_ankh"]},
        },
        {
            "label": "Offer her a favour instead",
            "description": "'What do you need?' Never ask a stranger that.",
            "critical_success": "She just wants help carrying her shopping home. You do it, and she gives you the Ankh and a slice of cake.",
            "success": "She wants a letter posted 'to the other side'. You post it in the normal post box. It seems to work. The Ankh is yours.",
            "mild_success": "She wants a year off your life. She says it like a joke. The Ankh is yours. You feel a little bit older.",
            "mild_failure": "She wants your shadow. You say no. She shrugs and leaves.",
            "failure": "She wants your shadow and you say yes before you think. No Ankh, and you look strange in sunlight now.",
            "critical_failure": "She wants your name. You give it. For a week, nobody can remember what to call you.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-M", "stress": "+M"},
            "sets": {"flags": ["item_ankh"]},
        },
        {
            "label": "Steal it while she isn't looking",
            "description": "She's wearing very dark glasses.",
            "critical_success": "You palm it smoothly. As you walk away, she chuckles. 'Good hands,' she says, without turning. The Ankh is yours.",
            "success": "You slip it into your pocket. Nobody notices. The Ankh is yours, and it feels heavier than it should.",
            "mild_success": "You get it, though the cushion comes too. The Ankh is yours.",
            "mild_failure": "She grabs your wrist without looking. 'Rude,' she says, and the stall is gone.",
            "failure": "She grabs your wrist and you feel suddenly, deeply unlucky.",
            "critical_failure": "She grabs your wrist, and you feel the life drain out of you a little. 'That's for trying,' she says.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-M", "stress": "+M"},
            "sets": {"flags": ["item_ankh"]},
        },
        {
            "label": "Walk on by",
            "description": "Nothing that good comes for free.",
            "critical_success": "You walk on and immediately find a twenty-pound note. Maybe that's what luck feels like.",
            "success": "You walk on. When you look back, the stall is gone.",
            "mild_success": "You walk on, wondering. The stall is gone when you look back.",
            "mild_failure": "You think about the Ankh all day.",
            "failure": "You dream about the old woman. She's laughing.",
            "critical_failure": "You dream about the old woman every night for a week. She's counting.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
