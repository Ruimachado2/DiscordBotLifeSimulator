# The town mystery, part two: the scene of the crime. Footprints and a note.
# Booked by engine/mystery.py; the clues are always true.

EVENT = {
    "id": "mystery_scene",
    "title": "{case}: Behind the Tape",
    "description": (
        "Inspector Dimmock lets you behind the tape at {case_scene}. He has drawn round "
        "everything in chalk, including a wasp.\n\n"
        "There are footprints. There's a note that says SORRY. 'I'd thought of looking at "
        "those,' he says, 'but then it was lunch.' It's starting to rain, so there's time to "
        "do one thing well."
    ),
    "followup_only": True,
    "once": True,
    "conditions": {"flags": ["mystery_open"]},
    "options": [
        {
            "label": "Measure the footprints",
            "description": "Big shoes or small ones? It rules somebody out.",
            "critical_success": "You measure them twice, make a plaster copy of one and make a second copy to hold the door open. The inspector claps.",
            "success": "You get a good, clear measurement before the rain does.",
            "mild_success": "Most of them are washed away, but one is enough.",
            "mild_failure": "You measure them carefully. They're yours.",
            "failure": "You slip and sit on the evidence. It now says something about the size of your trousers.",
            "critical_failure": "The inspector walks over to see how you're getting on, straight through the lot, in a circle.",
            "checks": {"fitness": 1},
            "effects": {"intelligence": "+S"},
            "sets": {"flags": ["clue_shoes"]},
        },
        {
            "label": "Study the note",
            "description": "One word, but somebody had to hold the pen.",
            "critical_success": "You hold it up to the light, sniff it and nod. You could draw the hand that wrote it.",
            "success": "You look at the ink until you understand it. You know which hand held the pen.",
            "mild_success": "It takes you an hour, and you had it upside down for most of it, but you're sure.",
            "mild_failure": "You decide whoever wrote it was sorry. The inspector writes that down.",
            "failure": "The rain gets it. It now says SOY.",
            "critical_failure": "You blow your nose on it. There's a silence.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "sets": {"flags": ["clue_hand"]},
        },
        {
            "label": "Take charge of the crowd",
            "description": "Half the street has brought folding chairs.",
            "critical_success": "You have them in rows, by height, in five minutes. Somebody at the back was there on the day, and tells you exactly what they saw.",
            "success": "You move everyone back and sell the best places to stand. The inspector has never felt so looked after.",
            "mild_success": "They move back one chair each. It's a start.",
            "mild_failure": "They'll only move if there's a second half. You promise there will be.",
            "failure": "They boo. Somebody throws a scone, and it's a good arm.",
            "critical_failure": "The crowd takes charge of you. You spend the afternoon holding coats.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "critical_success_sets": {"flags": ["clue_any"]},
            "money_gained": {"success": "+XS"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Hold the umbrella",
            "description": "Let the professional work.",
            "critical_success": "Dry for once, the inspector has a thought. It's his first this year, and it's a good one.",
            "success": "He looks at everything twice and finds nothing, but he's very grateful, and there's soup.",
            "mild_success": "You stay dry. He tells you about his knees.",
            "mild_failure": "The wind turns it inside out. You're both soaked, and no wiser.",
            "failure": "The umbrella goes, with the inspector's hat and a good deal of the tape.",
            "critical_failure": "The umbrella comes down on the one thing you hadn't looked at yet. There's now nothing to look at.",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "critical_success_sets": {"flags": ["clue_any"]},
        },
    ],
}
