# The Driving Examiner

EVENT = {
    "id": "admin_badger_driving_examiner",
    "title": "The Driving Examiner",
    "description": (
        "It's your driving test. Your examiner gets into the passenger "
        "seat. He's wearing a long beige mac and a hat, and he's quite "
        "clearly three badgers standing on each other's shoulders.\n\n"
        "'Proceed when ready,' says the middle badger. The top badger "
        "writes something on his clipboard. The bottom one is doing the pedals."
    ),
    "stages": ["teen", "young_adult"],
    "conditions": {"experiences": ["-driving"]},
    "weight": 6,
    "options": [
        {
            "label": "Drive perfectly",
            "sets": {"experiences": ["driving"]},
            "description": "Mirror, signal, manoeuvre. Don't mention the badgers.",
            "critical_success": "You pass with zero faults. The badgers shake your hand, one paw at a time, and give you a lift home, all three of them driving.",
            "success": "You pass. The top badger says 'very tidy'. The bottom badger was doing the brakes, but you still pass.",
            "mild_success": "You pass with six minors, all for 'nervous glancing at examiner'. Fair.",
            "mild_failure": "You fail the parallel parking, mostly because the bottom badger kept honking.",
            "failure": "You fail and the badgers say you'll need to take it again with 'their supervisor'. Their supervisor is a stoat.",
            "critical_failure": "You stall on a level crossing. The badgers flee. The car is towed with you still in it.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+L", "stress": "-M", "money": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Show off a handbrake turn",
            "description": "Examiners love confidence.",
            "critical_success": "A flawless spin, right into a parking space. The badgers are speechless, then give you a perfect score and ask for lessons.",
            "success": "The car spins, stops neatly, and the badgers burst into applause. Against all the rules, you pass.",
            "mild_success": "It's more of a handbrake wobble, but the badgers seem quietly impressed and pass you.",
            "mild_failure": "You spin onto the verge. The badgers fall apart, literally, into three cross badgers.",
            "failure": "You spin into a bus shelter. The car's a write-off and so is your back.",
            "critical_failure": "You spin, and spin, and keep spinning down the hill into the duck pond.",
            "checks": {"fitness": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "money": "-S"},
            "failure_effects": {"health": "-XL"},
            "sets": {"flags": ["mood_smug"], "experiences": ["driving"]},
            "deadly": "Took the handbrake turn a bit too literally on a driving test",
            "money_lost": {"failure": "-L"},
        },
        {
            "label": "Ask if they're really badgers",
            "sets": {"experiences": ["driving"]},
            "description": "Someone has to say it.",
            "critical_success": "The badgers admit it and confide that the real examiner is on holiday in Spain. They pass you for your honesty and invite you to their sett.",
            "success": "There's a long silence. Then the middle badger says 'automatic pass'. Nobody mentions it again.",
            "mild_success": "They deny it but pass you anyway, with a note saying 'keep your opinions to yourself'.",
            "mild_failure": "They're offended and fail you for 'species-ist remarks'.",
            "failure": "They report you to the badger union, who blacklist you from every driving test in the county.",
            "critical_failure": "They take off the coat. It's four badgers, actually. They're furious you counted wrong.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Cancel the test and get the bus",
            "description": "Buses don't have badgers. Usually.",
            "critical_success": "The bus driver is so lovely that you decide to never drive. You save a fortune and make a new friend.",
            "success": "You get the bus home and watch the world go by. Much calmer.",
            "mild_success": "You get the bus. It's late, but you have a nice chat with a pensioner.",
            "mild_failure": "The test fee isn't refunded. There was a form you needed to fill in.",
            "failure": "The badgers are on the bus. They sit behind you all the way home, writing notes.",
            "critical_failure": "The bus driver is also three badgers. They're the same badgers. They fail you anyway.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"stress": "-M"},
        },
    ],
}
