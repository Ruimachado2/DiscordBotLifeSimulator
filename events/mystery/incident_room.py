# The town mystery, part four: a last chance to find what's missing before
# the accusation. Booked by engine/mystery.py; the clues are always true.

EVENT = {
    "id": "mystery_incident_room",
    "title": "{case}: The Incident Room",
    "description": (
        "The incident room is the back of the chip shop. There's a board with six photos, "
        "and Inspector Dimmock has joined them all up with red wool. He has run out of wool "
        "and joined the last one with a chip.\n\n"
        "'It was one of them,' he says. 'I'm sure of that now.' The whole town wants a name "
        "in three days. What are you still missing?"
    ),
    "followup_only": True,
    "once": True,
    "conditions": {"flags": ["mystery_open"]},
    "options": [
        {
            "label": "Go back for the footprints",
            "description": "There must be one the rain didn't get.",
            "conditions": {"flags": ["-clue_shoes"]},
            "critical_success": "Under a flowerpot, dry as toast, is the best footprint you've ever seen. You nearly frame it.",
            "success": "There's one left, behind the drainpipe. One is plenty.",
            "mild_success": "It's half a footprint, but it's the useful half.",
            "mild_failure": "You find a footprint and follow it. It's the postie's, and it goes to your house.",
            "failure": "The council has washed the pavement, for the first time in nine years.",
            "critical_failure": "You find one, step back to admire it, and step back a bit more.",
            "checks": {"fitness": 1},
            "effects": {"intelligence": "+S"},
            "sets": {"flags": ["clue_shoes"]},
        },
        {
            "label": "Look at the note again",
            "description": "Which hand wrote it?",
            "conditions": {"flags": ["-clue_hand"]},
            "critical_success": "You copy it out with each hand until your copy and the note are twins. That settles it.",
            "success": "There it is, in the ink, plain as anything. You wonder how nobody saw it.",
            "mild_success": "You squint until your eyes water, and then you see it.",
            "mild_failure": "Somebody has wrapped chips in it. You can read the word 'sorry' and the word 'haddock'.",
            "failure": "You're sure it says SORRY. You were sure of that before.",
            "critical_failure": "You give it to the inspector to hold. He gives it to the man with the fryer.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "sets": {"flags": ["clue_hand"]},
        },
        {
            "label": "Work out the time",
            "description": "When was it done? Somebody was awake.",
            "conditions": {"flags": ["-clue_hours"]},
            "critical_success": "You lay the whole day out in salt and vinegar sachets, and there's one gap. That's when.",
            "success": "You go through every story again until only one time is left standing.",
            "mild_success": "It takes three pots of tea and a row, but you've got it.",
            "mild_failure": "You work out when it wasn't. That's most of the day gone, but not enough of it.",
            "failure": "You prove it happened next Thursday. You check it twice.",
            "critical_failure": "You prove it was you. The inspector is very nice about it.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+XS", "intelligence": "+S"},
            "sets": {"flags": ["clue_hours"]},
        },
        {
            "label": "Tip out the inspector's pockets",
            "description": "He keeps things. He doesn't always say.",
            "critical_success": "String, a sandwich, a whistle, and a clue in a little bag marked CLUE. 'Oh, that,' he says.",
            "success": "Somewhere between the mints and the fluff is something you hadn't thought of.",
            "mild_success": "Most of it's fluff. One bit of it isn't.",
            "mild_failure": "Mints. So many mints.",
            "failure": "There's a mousetrap in the left one. He says he'd been wondering where the noise came from.",
            "critical_failure": "You find a warrant for your own arrest, half filled in, with a drawing of you. The nose is unkind.",
            "difficulty": "hard",
            "effects": {"happiness": "+XS"},
            "sets": {"flags": ["clue_any"]},
        },
        {
            "label": "Have the chips",
            "description": "Nobody ever solved anything hungry.",
            "critical_success": "They're the best chips of your life. You and the inspector don't say a word for an hour, and it's perfect.",
            "success": "Hot, salty and just what you needed. The board looks friendlier now.",
            "mild_success": "They're a bit soggy, but so's the inspector, and it's nice to have company.",
            "mild_failure": "You eat the one holding the board together. A photo falls off.",
            "failure": "You drop them on the board. Everyone looks guilty in gravy.",
            "critical_failure": "The inspector takes your last chip. Now there are two crimes.",
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
        },
    ],
}
