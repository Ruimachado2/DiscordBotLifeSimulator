# The Shrink Ray

EVENT = {
    "id": "invent_shrink_ray",
    "title": "The Shrink Ray",
    "description": (
        "After years in the shed, it works: a shrink ray, made from a "
        "hairdryer, a satellite dish and a kitchen whisk. You've already "
        "shrunk the lawnmower to the size of a matchbox.\n\n"
        "The ray hums. A little red light blinks. Somewhere a cat looks "
        "up, sensing danger."
    ),
    "stages": ["adult", "senior"],
    "options": [
        {
            "label": "Test it on yourself",
            "description": "Science demands sacrifice.",
            "critical_success": "You shrink, explore the garden as an ant sees it, make friends with a beetle and grow back perfectly. Best day of your life.",
            "success": "You shrink to the size of a mouse, have a lovely ride on a bumblebee and grow back in time for tea.",
            "mild_success": "You shrink for an hour and get stuck in a teacup. Mostly fun.",
            "mild_failure": "You only shrink your left hand. It takes a week to wear off.",
            "failure": "You shrink and are chased round the garden by a robin. You grow back covered in scratches.",
            "critical_failure": "You shrink to the size of a crumb. The hoover is already on.",
            "checks": {"health": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "intelligence": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Shrunk to the size of a crumb and hoovered up",
        },
        {
            "label": "Shrink your bills",
            "description": "Point it at the pile of envelopes.",
            "critical_success": "The bills shrink and so do the numbers on them. Your gas bill is now 3p. The gas company can't explain it.",
            "success": "The bills are now tiny. You need a magnifying glass to read them, and that feels like a win.",
            "mild_success": "The envelopes shrink, but the amounts stay the same. Small comfort.",
            "mild_failure": "The bills shrink, then multiply. You now have forty tiny bills.",
            "failure": "You miss and shrink the kettle. No tea for a week.",
            "critical_failure": "You shrink your bank card. It falls down a crack in the floorboards. Gone forever.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S", "failure": "-XS", "mild_failure": "-XS"},
            "effects": {"money": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Sell it to the army",
            "conduct": "selfish",
            "description": "They'd pay a fortune.",
            "critical_success": "The army buys it for a huge amount of money, then uses it only to make their tanks easier to park.",
            "success": "A general gives you a big cheque and a medal for services to whisks.",
            "mild_success": "They buy it but pay you in tins of army stew.",
            "mild_failure": "They test it, and it shrinks their general. They want a refund and a bigger general.",
            "failure": "They shrink your shed and take it away 'for research'. It comes back a month later, in an envelope.",
            "critical_failure": "They shrink you by accident during the demonstration and keep you in a jar labelled 'Prototype'.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+L", "stress": "+S"},
            "failure_effects": {"happiness": "-M"},
            "money_lost": {"failure": "-M"},
        },
        {
            "label": "Dismantle it for everyone's good",
            "description": "No one should have this power. Especially you.",
            "critical_success": "You dismantle it and feel a deep sense of peace. The lawnmower grows back to full size as a thank-you.",
            "success": "You dismantle it carefully. The world is safe and you feel quite noble.",
            "mild_success": "It's dismantled, though one tiny lawnmower is still loose in the garden.",
            "mild_failure": "You miss a bit. Your slippers are now doll-sized.",
            "failure": "It fires as you take it apart and your house is now the size of a dolls' house. You're outside it until Thursday.",
            "critical_failure": "It fires as you unplug it and shrinks your whole garden. The neighbours have a new pond: yours.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_lost": {"failure": "-L"},
            "standing": {"critical_failure": {"neighbours": "-2"}},
        },
    ],
}
