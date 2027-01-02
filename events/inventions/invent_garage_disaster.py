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
            "description": "All or nothing.",
            "critical_success": "The machine does every chore in your house, then your neighbours' chores, then fills the council's potholes. You get a medal and a lot of free tea.",
            "success": "In ten seconds the machine washes the dishes, mows the lawn, folds the laundry and alphabetises your spice rack. Your neighbours come round just to watch it work.",
            "mild_success": "The machine does all the chores, but in the wrong order. The dishes are mown, the lawn is folded and the laundry has been alphabetised.",
            "mild_failure": "The machine coughs, fires a sock into your forehead and powers down. You have a lump, a headache and still no clean dishes.",
            "failure": "The machine roars into life, hoovers up a neighbour's cat (who is fine, but furious), shoots the laundry over the fence and fires the garage roof into the next town. The council wants to talk to you.",
            "critical_failure": "The machine launches you through the garage roof with the laundry. You land in next door's pond, a bit burnt, bruised and wrapped in a fitted sheet.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "money_lost": {"critical_failure": "-M", "failure": "-M"},
            "effects": {"happiness": "+L", "intelligence": "+S", "stress": "+S"},
            "failure_effects": {"health": -30, "happiness": -15},
            "standing": {
                "failure": {"council": "-1"},
                "success": {"neighbours": "+1"},
                "critical_success": {"neighbours": "+2", "council": "+2"},
            },
            "deadly": "Taken out by the Automatic Everything Machine",
        },
        {
            "label": "Test it on one small chore",
            "description": "Start with a single sock.",
            "critical_success": "The machine folds the sock into an origami swan, then a second sock into a second swan. They seem to be in love. You feel like a genius.",
            "success": "The machine folds the sock into a perfect little square. It's a small win, but you feel like a genius and the machine seems very proud of itself.",
            "mild_success": "The machine folds the sock perfectly, but it's now the size of a postage stamp. It just doesn't fit anything any more.",
            "mild_failure": "The machine eats the sock. Just the one. It refuses to give it back and burps every time you go near it.",
            "failure": "The machine takes one look at the sock and unravels it into a single thread four kilometres long. You are still finding bits of it in the hedge.",
            "critical_failure": "The machine eats the sock, then every sock in the house, then your shoes. It is now wearing all of them on its six new legs.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"intelligence": "+M", "happiness": "+S"},
        },
        {
            "label": "Sell it to a neighbour",
            "conduct": "selfish",
            "description": "Let someone else find out what it does.",
            "critical_success": "Derek pays handsomely, the machine works beautifully, and the whole street places orders. The money pours in, with pie on Sundays.",
            "success": "Your neighbour Derek pays you a good amount of money. The machine works perfectly for him, and he brings you a homemade pie every week as a thank-you.",
            "mild_success": "Derek pays you, but mostly in pie. Lots of pie. There's a small amount of actual money baked into the third one.",
            "mild_failure": "Derek's machine only does one chore: it irons his cat. Derek asks for half the money back. The cat would like an apology.",
            "failure": "Derek turns it on and the machine knits him into a giant woolly cocoon. The fire brigade has to cut him out. He sends you the bill and a very angry knitted letter.",
            "critical_failure": "The machine knits Derek's whole house into a giant tea cosy. Derek sues, the fire brigade sues, and the local knitting circle sues for copyright.",
            "checks": {"social": 1, "money": 1},
            "critical_success_effects": {"money": 1500},
            "effects": {"money": "+S", "social": "+S"},
            "standing": {
                "success": {"neighbours": "+1"},
                "critical_success": {"neighbours": "+1"},
                "failure": {"neighbours": "-1"},
                "critical_failure": {"neighbours": "-2"},
            },
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Run away from the garage",
            "description": "It's whistling louder. Leave.",
            "critical_success": "You escape, and the machine powers down so politely that it leaves a note. You turn the parts into a birdhouse so grand the birds hold parties in it.",
            "success": "You sprint out just as the machine gives a cheerful toot and quietly powers down. You come back the next day and decide to use the parts to make a nice birdhouse instead.",
            "mild_success": "You escape, but it takes you three laps of the garden to find the gate. You arrive at the pub out of breath and very sweaty.",
            "mild_failure": "You run, it follows for one street, then gives up and goes home to iron the curtains. You're safe, but you've twisted your ankle.",
            "failure": "The machine follows you. It's surprisingly fast. You spend the afternoon being chased around the village by a smoking, whistling pile of remote controls that keeps trying to iron your trousers while you're wearing them.",
            "critical_failure": "The machine follows you to the shops, the bank and the doctor's surgery, where it tries to give you a check-up. You wake up fully ironed.",
            "checks": {"health": 1},
            "effects": {"health": "+M", "stress": "-M"},
        },
    ],
}
