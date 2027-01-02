# The Unwritten Law of the Dodgems

EVENT = {
    "id": "fair_dodgems",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Secret Rule of the Dodgems",
    "description": (
        "A man in car nine is driving round the edge, indicating, and refusing to bump anybody. "
        "The other drivers are looking to you."
    ),
    "options": [
        {
            "label": "Ram him",
            "description": "Somebody has to.",
            "critical_success": "A perfect crash into his side. He laughs for the first time in years, thanks you with tears in his eyes and buys you chips.",
            "success": "A crunch, a cheer, and order is restored to the floor.",
            "mild_success": "A gentle clonk. He looks mildly surprised.",
            "mild_failure": "He signals, swerves neatly and you hit the wall.",
            "failure": "You crick your neck and he finishes the ride without a scratch.",
            "critical_failure": "You spin backwards for the whole ride while everyone takes turns on you.",
            "checks": {"fitness": 1},
            "effects": {"money": "-XS", "happiness": "+M"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Drive properly at him",
            "description": "Fight manners with better manners.",
            "conditions": {"experiences": ["driving"]},
            "critical_success": "You turn the car round so perfectly that the man running the ride stops it so people can admire it.",
            "success": "You use your signals even better than he does. He gives up with a serious nod.",
            "mild_success": "You hold your lane and he holds his. A draw.",
            "mild_failure": "Your careful driving makes you everyone's favourite target.",
            "failure": "You look for a mirror that isn't there and get hit from three sides.",
            "critical_failure": "He complains that you don't keep to your lane, and the man running the ride bans you for the rest of the year.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "intelligence": "+S", "happiness": "+S"},
        },
        {
            "label": "Join him on the outside",
            "description": "He may be onto something.",
            "critical_success": "Soon every car is going round in a stately queue. It's the most peaceful three minutes anyone's had all year.",
            "success": "A calm lap or five. You feel yourself relax.",
            "mild_success": "Pleasant enough, with one bump from a small cowboy.",
            "mild_failure": "The small cowboy now lives only to bump into you.",
            "failure": "Your car dies in the middle and you're bumped until the music stops.",
            "critical_failure": "The crowd boos the pair of you. He claims he's never seen you before.",
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
        {
            "label": "Watch from the rail",
            "description": "Save your neck.",
            "critical_success": "Your running commentary draws a crowd and a hat full of coins.",
            "success": "You see the whole drama unfold and tell it very well afterwards.",
            "mild_success": "A nice lean on a rail.",
            "mild_failure": "The rail has just been painted.",
            "failure": "A flying shoe from car four catches you on the ear.",
            "critical_failure": "You're mistaken for the operator and shouted at about tokens for half an hour.",
            "money_gained": {"critical_success": "+S"},
            "difficulty": "easy",
            "effects": {"stress": "-XS"},
        },
    ],
}
