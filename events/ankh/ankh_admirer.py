# For owners of the Ankh (engine/ankh.py): someone else wants to live for ever.

EVENT = {
    "id": "ankh_admirer",
    "title": "Someone Has Been Trying Your Windows",
    "description": (
        "There are footprints in the flower bed, a ladder that isn't yours against the "
        "wall, and a note pushed through the letterbox in purple ink: 'I KNOW YOU "
        "HAVE IT. I NEED IT MORE. I AM VERY DARK INSIDE.'\n\n"
        "It's signed 'The Raven'. The handwriting has little hearts over the i's."
    ),
    "weight": 0.4,
    "conditions": {"flags": ["item_ankh"]},
    "options": [
        {
            "label": "Hide the Ankh somewhere clever",
            "description": "Somewhere nobody would ever look. Somewhere you'll remember.",
            "critical_success": "You hide it inside a hollowed-out cookbook. The Raven searches the house for an hour and leaves with nothing but a recipe for scones. The Ankh is safe.",
            "success": "You hide it in the toilet cistern, in a sandwich bag. The Raven never thinks to look. The Ankh is safe.",
            "mild_success": "You hide it in a sock drawer. The Raven gets as far as the socks, then sneezes and flees. The Ankh is safe.",
            "mild_failure": "You hide it so cleverly you can't find it again. The house is turned upside down. No Ankh, anywhere.",
            "failure": "You hide it under the doormat. The Raven finds it in four seconds. The Ankh is gone.",
            "critical_failure": "You hide it in the bin, and the bin men come the next morning. The Ankh is gone, and somewhere a landfill will never die.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["-item_ankh"]},
        },
        {
            "label": "Wait up and catch them in the act",
            "description": "A torch, a flask of tea and a cricket bat. Just in case.",
            "critical_success": "You catch The Raven halfway up the ladder. They're fifteen, very sorry, and leave with a firm talking-to and a biscuit. The Ankh is safe, and you feel brilliant.",
            "success": "The Raven turns up at midnight, sees your torch, screams and runs off. The Ankh is safe.",
            "mild_success": "You fall asleep, but your snoring scares The Raven off. The Ankh is safe.",
            "mild_failure": "You doze off. The Raven tries every window, finds none open, and leaves a rude poem. You're exhausted.",
            "failure": "You chase The Raven into the garden and trip over the ladder. They get away, laughing in a dark way.",
            "critical_failure": "You fall off the ladder while chasing The Raven and land in the rose bush. They don't even get the Ankh. You just hurt.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-M", "stress": "+S"},
        },
        {
            "label": "Write The Raven a letter back",
            "description": "Purple ink. Hearts over your i's too. Talk it out.",
            "critical_success": "You become pen pals. The Raven decides they don't need to live for ever, just until their exams. They send you a poem about it. The Ankh is safe.",
            "success": "The Raven writes back, apologises for the footprints, and asks for advice about a crush. The Ankh is safe.",
            "mild_success": "The Raven writes back 'FINE' and nothing else. The ladder vanishes overnight. The Ankh is safe.",
            "mild_failure": "The Raven corrects your spelling in red pen and sends it back.",
            "failure": "The Raven writes back eleven pages about how nobody understands them. Then you get another eleven.",
            "critical_failure": "The Raven publishes your letter online. Now three more people in dark coats are hanging around your gate.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Give the Ankh to The Raven",
            "description": "If it means that much to them. Living for ever is a lot of admin anyway.",
            "critical_success": "You leave the Ankh on the step with a note. The Raven writes back that it's the nicest thing anyone's ever done, and starts wearing yellow. The Ankh is gone, but you feel wonderful.",
            "success": "The Raven collects it that night and leaves a single black rose. The Ankh is gone. You feel lighter.",
            "mild_success": "The Raven takes it and leaves without a word, but the footprints stop. The Ankh is gone.",
            "mild_failure": "The Raven takes the Ankh and then complains that it's 'too shiny'. The Ankh is gone, and you're a bit hurt.",
            "failure": "The Raven takes the Ankh and also your garden gnome. The Ankh is gone.",
            "critical_failure": "The Raven takes the Ankh and leaves a note saying it was a dare. The Ankh is gone. You feel very silly.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["-item_ankh"]},
            "failure_sets": {"flags": ["-item_ankh"]},
        },
    ],
}
