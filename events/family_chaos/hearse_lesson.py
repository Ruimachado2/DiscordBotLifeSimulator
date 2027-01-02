# Driving Lessons in a Hearse

EVENT = {
    "id": "family_hearse_lesson",
    "stages": ["teen", "young_adult"],
    "conditions": {"experiences": ["-driving"]},
    "weight": 6,
    "title": "Driving Lessons in a Hearse",
    "description": (
        "Dad has bought a second-hand hearse to teach you to drive. It was "
        "very cheap. It still has the flowers in the back that spell out "
        "'NAN'.\n\n"
        "Everybody you pass takes off their hat. Dad says that's a good "
        "sign. Today's lesson is the dual carriageway."
    ),
    "options": [
        {
            "label": "Take the dual carriageway",
            "sets": {"experiences": ["driving"]},
            "description": "Mirror, signal, move. Very seriously.",
            "critical_success": "You drive so smoothly that a funeral procession follows you by mistake and thanks you at the end. Dad is so proud he cries. You can drive!",
            "success": "You merge, overtake and exit perfectly. Traffic slows respectfully around you. Dad gives you a high five and says you can drive now.",
            "mild_success": "You make it, very slowly. Three funerals overtake you, but Dad says that counts: you can drive.",
            "mild_failure": "You stall on the slip road. A queue of mourners gathers and several start to cry.",
            "failure": "You take the roundabout at fifty. The flowers spelling 'NAN' fly out and land on a bus.",
            "critical_failure": "You press the pedal hard, the brakes are as old as the car, and the hearse finally gets a passenger.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "intelligence": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Crashed a hearse on a driving lesson, which saved a lot of time",
        },
        {
            "label": "Practise in the supermarket car park",
            "description": "Lots of space. Lots of trolleys.",
            "critical_success": "You park in one perfect move between two vans. Shoppers applaud and a security guard salutes.",
            "success": "You practise all afternoon and get really good at reversing. Dad buys you a celebration pasty.",
            "mild_success": "You hit a trolley, but only one, and it was already a bit bent.",
            "mild_failure": "You do six laps looking for a space. People think it's a very slow, very sad parade.",
            "failure": "You reverse into the trolley shelter. It folds up like a deckchair.",
            "critical_failure": "You drive through the automatic doors and into the frozen food aisle. Dad pays for the doors and hands you the bill for the freezers.",
            "money_lost": {"critical_failure": -150},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Refuse to drive a hearse",
            "description": "Ask for a normal car like a normal person.",
            "critical_success": "Dad gives in and swaps the hearse for a lovely little car. It turns out he only bought the hearse to see your face.",
            "success": "Dad grumbles but books you proper lessons. Your instructor has a car with no flowers in it at all.",
            "mild_success": "Dad agrees to take the flowers out, at least. It still looks like a hearse, but less like a nan.",
            "mild_failure": "Dad sulks and drives you everywhere in the hearse instead. You arrive everywhere like a vampire.",
            "failure": "Dad sells the hearse and buys a milk float. Lessons continue at four miles an hour.",
            "critical_failure": "Dad starts a business doing 'hearse taxis' and makes you the driver. It's very popular at Halloween.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Pick up your mates in it",
            "description": "Dad can drive. It's actually quite roomy in the back.",
            "critical_success": "Your mates think it's the coolest car in town. You become known as 'the one with the hearse', which is a compliment.",
            "success": "Five of you pile in and Dad drives you to the seaside. People take off their hats the whole way. Brilliant.",
            "mild_success": "Your mates ride in the back, lying down, waving at people. Some of the people faint.",
            "mild_failure": "A policeman pulls you over to ask why there are people in the coffin space.",
            "failure": "Your mate's mum sees him climbing out of the back of a hearse and has to sit down.",
            "critical_failure": "Dad parks outside a real funeral by mistake and your mates climb out in front of the vicar.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
