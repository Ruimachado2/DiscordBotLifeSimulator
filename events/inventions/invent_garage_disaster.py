# The Garage Invention

EVENT = {
    "id": "invent_garage_disaster",
    "title": "The Garage Invention",
    "description": (
        "After three weeks in the garage with a soldering iron, a leaf "
        "blower and a box of old remote controls, you have built the "
        "Automatic Everything Machine. It's meant to do all the chores at once.\n\n"
        "It is currently vibrating, smoking slightly, and has started to "
        "whistle the national anthem of a country that doesn't exist."
    ),
    "options": [
        {
            "label": "Switch it on full power",
            "description": "Go big or go home.",
            "success": "In ten seconds the machine washes the dishes, mows the lawn, folds the laundry and alphabetises your spice rack. Your neighbours come round just to watch it work.",
            "failure": "The machine roars into life, hoovers up the cat (who is fine, but furious), shoots the laundry over the fence and launches the garage roof into the next postcode. The council would like a word.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "intelligence": "+S", "stress": "+S"},
            "failure_effects": {"health": "-XL", "happiness": "-S"},
            "deadly": "Taken out by the Automatic Everything Machine"
        },
        {
            "label": "Test it on one small chore",
            "description": "Start with a single sock.",
            "success": "The machine folds the sock into a perfect little square. It's a small win, but you feel like a genius and the machine seems very proud of itself.",
            "failure": "The machine takes one look at the sock and unravels it into a single thread four kilometres long. You are still finding bits of it in the hedge.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"}
        },
        {
            "label": "Sell it to a neighbour",
            "description": "Let someone else find out what it does.",
            "success": "Your neighbour Derek pays you a tidy sum. The machine works perfectly for him, and he brings you a homemade pie every week as a thank-you.",
            "failure": "Derek turns it on and the machine knits him into a giant woolly cocoon. The fire brigade has to cut him out. He sends you the bill and a strongly worded knitted letter.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "+S", "social": "+S"}
        },
        {
            "label": "Run away from the garage",
            "description": "It's whistling louder. Leave.",
            "success": "You sprint out just as the machine gives a cheerful toot and quietly powers down. You come back the next day and decide to use the parts to make a nice birdhouse instead.",
            "failure": "The machine follows you. It's surprisingly fast. You spend the afternoon being chased around the village by a smoking, whistling pile of remote controls that keeps trying to iron your trousers while you're wearing them.",
            "checks": {"health": 1},
            "effects": {"health": "+M", "stress": "-M"}
        }
    ]
}
