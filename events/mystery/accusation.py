# The town mystery, part five: the channel says who did it. The truth decides,
# not the dice (engine/mystery.py). Booked by engine/mystery.py.

from ._accuse import accusations

EVENT = {
    "id": "mystery_accusation",
    "title": "{case}: Everyone in One Room",
    "description": (
        "Inspector Dimmock has got all six suspects into the church hall. It's the right way "
        "to do it, he says: he's seen it on television. There's an urn.\n\n"
        "The whole town has come. He clears his throat, says 'One of you...' and turns to you, "
        "because that's as far as he'd got.\n\n"
        "Look at the clues, look at the suspects, and say who it was. The dice won't save you: "
        "if they did it, they did it."
    ),
    "followup_only": True,
    "once": True,
    "conditions": {"flags": ["mystery_open"]},
    "options": [
        *accusations(last_chance=False),
        {
            "label": "Ask for more time",
            "description": "Go over it all again. If this works you find another clue, but the next go is the last.",
            "critical_success": "You ask everyone to walk across the hall, sign the book and yawn. It takes a minute, and it tells you something you didn't know.",
            "success": "You go back over everything, slowly, while they queue for the urn. You'd missed something.",
            "mild_success": "It's a long evening and the tea runs out, but you do spot something.",
            "mild_failure": "You go over it all again and it's all still there. Nothing new.",
            "failure": "The hall's booked for line dancing at eight. You lose your place, and a clog lands on your notes.",
            "critical_failure": "Everybody has to give up another evening, and they'd like you to know that. Nobody helps you stack the chairs.",
            "difficulty": "easy",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+S", "intelligence": "+XS"},
            "sets": {"flags": ["clue_any"]},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
