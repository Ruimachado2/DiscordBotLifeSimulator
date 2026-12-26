# The way into Lintwold, the land behind the coats (events/lintwold/).
# Once through, the character is stuck there for a few days until the
# way out shows itself (lintwold_way_out).

EVENT = {
    "id": "home_back_of_the_wardrobe",
    "title": "The Back of the Wardrobe",
    "weight": 0.13,
    "description": (
        "Looking for a jumper, you push past the coats at the back of the "
        "wardrobe. And past more coats. And more. There shouldn't be this "
        "many coats. Something soft and grey is falling from above, like "
        "snow, and there's a faint sound of distant clinking."
    ),
    "options": [
        {
            "label": "Keep walking through the coats",
            "description": "It's probably fine. It's only coats.",
            "critical_success": "The coats part onto a silver valley of drifting lint under a violet sky. It is the most beautiful thing you have ever seen. You are in Lintwold.",
            "success": "You step out of the coats into a grey, fluffy land where it snows lint. A signpost says LINTWOLD. The way back has gone.",
            "mild_success": "You stumble out into a field of soft grey fluff. It's quite nice, if you ignore that the wardrobe has vanished behind you.",
            "mild_failure": "You trip over a lost shoe and roll out of the coats into a lint drift. You're in Lintwold, sneezing, and the wardrobe has gone.",
            "failure": "The coats close behind you like a curtain. You're in a cold, grey land of lint, and you've left your jumper behind.",
            "critical_failure": "You fall out of the coats, down a lint slope and land in a heap at the bottom of Lintwold. Bruised, fluffy and very lost.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_effects": {"health": "-S"},
            "sets": {"place": "lintwold"},
            "failure_sets": {"place": "lintwold"},
        },
        {
            "label": "Shut the door and lean on it",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_back_of_the_wardrobe",
                                "option": "keep_walking_through_the_coats",
                            },
                        ],
                    },
                    "success": "You know exactly where those coats go, and you have things to do. You lean until the clinking stops.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_back_of_the_wardrobe",
                                "option": "go_in_with_a_torch_and_a_sandwich",
                            },
                        ],
                    },
                    "success": "You know exactly where those coats go, and you have things to do. You lean until the clinking stops.",
                },
            ],
            "description": "Nope. Absolutely not. Not today.",
            "critical_success": "You slam the door, wedge a chair under the handle and make a cup of tea. Later you find your jumper in the drawer, where it always was.",
            "success": "You shut the wardrobe and back away. The clinking stops. You decide you didn't need a jumper that badly.",
            "mild_success": "You shut the door. It creaks open again. You shut it again, and tape it, and it stays shut. Probably.",
            "mild_failure": "As you lean on the door, a coat sleeve curls round your wrist and gently pulls you back in. You're in Lintwold.",
            "failure": "The door swings open by itself and the coats breathe in. So do you. When you breathe out, you're in Lintwold.",
            "critical_failure": "The wardrobe tips over onto you, and when you climb out of it, you're not in your bedroom. You're in Lintwold, with a lump on your head.",
            "checks": {"stress": -1, "fitness": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "critical_failure_effects": {"health": "-S"},
            "failure_sets": {"place": "lintwold"},
        },
        {
            "label": "Go in with a torch and a sandwich",
            "description": "If you're going to get lost, get lost prepared.",
            "critical_success": "You march into Lintwold well fed and well lit. The locals are so impressed by the torch they think you're a minor god.",
            "success": "You stride out of the coats into Lintwold with a torch in one hand and a cheese sandwich in the other. Ready for anything.",
            "mild_success": "You arrive in Lintwold with the torch. The sandwich got eaten on the way. By you. Nerves.",
            "mild_failure": "The torch batteries die the moment you arrive in Lintwold. The sandwich is now mostly lint.",
            "failure": "A moth the size of a dog steals the sandwich the moment you arrive in Lintwold. The torch attracts more moths.",
            "critical_failure": "You drop the torch, trip over it and fall into Lintwold face first. The sandwich lands jam side down on you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "fitness": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_effects": {"health": "-XS"},
            "sets": {"place": "lintwold"},
            "failure_sets": {"place": "lintwold"},
        },
        {
            "label": "Send {pet} in first",
            "description": "Animals know about these things.",
            "conditions": {"pets": {"min": 1}},
            "critical_success": "{pet} trots into the coats and comes back with three lost socks, a button and a look that says 'don't'. You close the door for good.",
            "success": "{pet} sniffs the coats, sneezes and comes back out. That settles it. The wardrobe is left alone.",
            "mild_success": "{pet} disappears for a worrying minute, then reappears with lint on its nose. You don't ask. You shut the door.",
            "mild_failure": "{pet} vanishes into the coats. You go in after them, find them at once, and turn round. The wardrobe is gone. You're both in Lintwold.",
            "failure": "{pet} bolts into the coats. You chase them for what feels like an hour and come out into a grey land of lint. You're in Lintwold.",
            "critical_failure": "{pet} drags you into the coats by the sleeve. You both fall into a lint drift in Lintwold. {pet} seems to think it's hilarious.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"place": "lintwold"},
        },
    ],
}
