# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fitness_outdoor_gym_park [fitness/after_fitness_outdoor_gym_park.py]: chat_to_the_pensioner on a loss (in 2 to 8 days)
#   after_fitness_outdoor_gym_park_well [fitness/after_fitness_outdoor_gym_park_well.py]: chat_to_the_pensioner on a win (in 2 to 8 days)
# --- End of story links ---

# The council has put exercise machines in the park, with instructions nobody can read.

EVENT = {
    "id": "fitness_outdoor_gym_park",
    "faction": "council",
    "title": "The Council's Outdoor Gym",
    "description": (
        "The council has installed a row of exercise machines in the park, painted bright green. "
        "Each has a faded diagram showing a stick figure doing something that looks both "
        "impossible and slightly rude. There's a small plaque: 'Brought to you by the Parks "
        "Improvement Fund'.\n\n"
        "A pensioner is already using the machine marked 'Air Walker' and is going extremely fast."
    ),
    "options": [
        {
            "label": "Try every machine in order",
            "description": "Do it properly, left to right.",
            "critical_success": "You complete the circuit and the pensioner gives you a thumbs-up. You feel strong and a bit smug.",
            "success": "A fine workout. You find muscles you didn't know about and enjoy finding them.",
            "mild_success": "You do most of the machines. The last one is for something you can't identify.",
            "mild_failure": "The pull-down machine pulls you down. You stay there for a while.",
            "failure": "You trap your finger in the leg press. It's fine, but it's embarrassing.",
            "critical_failure": "The Air Walker picks up speed and you can't get off. It throws you clean over the bowling green and into the war memorial. The pensioner asks to go next.",
            "deadly": "Launched into orbit by the Air Walker in the park",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "text_variants": [
                {
                    "conditions": {"flags": ["gym_regular"]},
                    "success": "Your gym habit shows. You work through the whole row like you own it and still find a muscle you didn't know about.",
                    "failure": "The gym never had a leg press like this one. You trap your finger in front of a man walking a spaniel.",
                },
            ],
        },
        {
            "label": "Do what the stick figure does",
            "description": "Follow the diagram exactly.",
            "critical_success": "You perform the move perfectly. A small crowd gathers and a man films it for the council's newsletter.",
            "success": "You work out the diagram and do it right. A teenager says 'nice form'.",
            "mild_success": "You do the move, but the stick figure is a lot more flexible than you.",
            "mild_failure": "Your interpretation is creative, and wrong. A dog is confused.",
            "failure": "You pull something you didn't know could be pulled.",
            "critical_failure": "You take the diagram too literally and get stuck in a pose for ten minutes.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Chat to the pensioner",
            "description": "She seems to know what she's doing.",
            "critical_success": "She shows you the secret routine, gives you a flask of tea and invites you to join her walking club.",
            "success": "She teaches you three exercises and some gossip about the vicar.",
            "mild_success": "She chats for an hour and you don't get to use a single machine.",
            "mild_failure": "She talks about her knee for forty minutes. You know it well by the end.",
            "failure": "She challenges you to a race on the Air Walker. You lose horribly.",
            "critical_failure": "She challenges you to arm wrestling, and wins in nine seconds. A crowd saw.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Sit on a machine and have a snack",
            "description": "It's a very good bench, really.",
            "critical_success": "Your snack is excellent, the sun is warm and a passing jogger gives you a respectful nod.",
            "success": "A nice sit, a good sandwich and a feeling that you have contributed to the park.",
            "mild_success": "The sandwich is a bit squashed but it's a lovely day.",
            "mild_failure": "A pigeon eyes your crisps and wins.",
            "failure": "The machine moves under you and spills your drink.",
            "critical_failure": "The machine, with you on it, turns out to be a seesaw, and the sandwich ends up in the sky.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"fitness": "-XS"},
        },
    ],
}
