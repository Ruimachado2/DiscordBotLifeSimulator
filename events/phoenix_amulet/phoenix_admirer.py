# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   phoenix_raven_crush [phoenix_amulet/raven_crush.py]: write_the_raven_a_letter_back on a win (in 3 to 8 days)
# --- End of story links ---

# For owners of the Phoenix Amulet (engine/phoenix_amulet.py): someone else wants to live for ever.

EVENT = {
    "id": "phoenix_admirer",
    "title": "Someone Has Been Trying Your Windows",
    "description": (
        "There are footprints in the flower bed, a ladder that isn't yours against the wall, and a note pushed through the letterbox in purple ink: 'I KNOW YOU HAVE IT. I NEED IT MORE. I AM VERY DARK INSIDE.'\n\nIt's signed 'The Raven', on the back of a bank letter about a house loan. The handwriting has little hearts over the i's."
    ),
    "weight": 0.4,
    "conditions": {"flags": ["item_phoenix_amulet"]},
    "options": [
        {
            "label": "Hide the amulet somewhere clever",
            "description": "Somewhere nobody would ever look. Somewhere you'll remember.",
            "critical_success": "You hide it inside a hollowed-out cookbook. The Raven searches the house for an hour and leaves with nothing but a recipe for scones. The amulet is safe.",
            "success": "You hide it in the water tank of the toilet, in a sandwich bag. The Raven never thinks to look. The amulet is safe.",
            "mild_success": "You hide it in a sock drawer. The Raven gets as far as the socks, then sneezes and flees. The amulet is safe.",
            "mild_failure": "You hide it so cleverly you can't find it again. The house is turned upside down. No amulet, anywhere.",
            "failure": "You hide it under the doormat. The Raven finds it in four seconds. The amulet is gone.",
            "critical_failure": "You hide it in the bin, and the bin men come the next morning. The amulet is gone, and somewhere a rubbish tip will never die.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["-item_phoenix_amulet"]},
        },
        {
            "label": "Wait up and catch them in the act",
            "description": "A torch, a flask of tea and a cricket bat. Just in case.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_neighbour_deputy",
                                "outcome": "win",
                                "option": "accept_the_badge",
                            },
                        ],
                    },
                    "success": "You're the watch's sworn helper and you know it. The Raven sees your bottle-top badge in your torchlight, screams and runs.",
                    "failure": "You trip over the ladder while wearing the badge. This will have to be written down in the watch's book.",
                },
            ],
            "critical_success": "You catch The Raven halfway up the ladder. They're forty-three, very sorry, and leave with a firm talking-to and a biscuit. The amulet is safe, and you feel brilliant.",
            "success": "The Raven turns up at midnight, sees your torch, screams and runs off. The amulet is safe.",
            "mild_success": "You fall asleep, but your snoring scares The Raven off. The amulet is safe.",
            "mild_failure": "You doze off. The Raven tries every window, finds none open, and leaves a rude poem. You're exhausted.",
            "failure": "You chase The Raven into the garden and trip over the ladder. They get away, laughing in a dark way.",
            "critical_failure": "You fall off the ladder while chasing The Raven and land in the rose bush. They don't even get the amulet. You are just hurt.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -20, "stress": "+S"},
        },
        {
            "label": "Write The Raven a letter back",
            "key": "write_the_raven_a_letter_back",
            "description": "Write to them kindly, and talk it out.",
            "critical_success": "You start writing to each other. The Raven decides they don't need to live for ever, just until the house is paid for. They send you a poem about it. The amulet is safe.",
            "success": "The Raven writes back, apologises for the footprints, and asks for advice about a crush. The amulet is safe.",
            "mild_success": "The Raven writes back 'FINE' and nothing else. The ladder vanishes overnight. The amulet is safe.",
            "mild_failure": "The Raven corrects your spelling in red pen and sends it back.",
            "failure": "The Raven writes back eleven pages about how nobody understands them. Then you get another eleven.",
            "critical_failure": "The Raven publishes your letter online. Now three more people in dark coats are hanging around your gate.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Give the amulet to The Raven",
            "description": "If it means that much to them. Living for ever is a lot of paperwork anyway.",
            "critical_success": "You leave the amulet on the step with a note. The Raven writes back that it's the nicest thing anyone's ever done, and starts wearing yellow. The amulet is gone, but you feel wonderful.",
            "success": "The Raven collects it that night and leaves a single black rose. The amulet is gone. You feel lighter.",
            "mild_success": "The Raven takes it and leaves without a word, but the footprints stop. The amulet is gone.",
            "mild_failure": "The Raven takes the amulet and then complains that it's 'too shiny'. The amulet is gone, and you're a bit hurt.",
            "failure": "The Raven takes the amulet and also your garden gnome. The amulet is gone.",
            "critical_failure": "The Raven takes the amulet and leaves a note saying it was a dare. The amulet is gone. You feel very silly.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": 15},
            "sets": {"flags": ["-item_phoenix_amulet"]},
            "failure_sets": {"flags": ["-item_phoenix_amulet"]},
            "money_lost": {"failure": "-XS"},
        },
    ],
}
