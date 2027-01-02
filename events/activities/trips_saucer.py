# Take the Saucer Out

EVENT = {
    "id": "activity_saucer",
    "activity": True,
    "title": "Take the Saucer Out",
    "description": "Your saucer is parked round the back, humming.",
    "options": [
        {
            "label": "Pop up to Galactic Services",
            "description": "Meal deal and a browse.",
            "critical_success": "A parking space by the door and double loyalty points.",
            "success": "A smooth hop and a warm pasty.",
            "mild_success": "You only get there on your second try round the planet.",
            "mild_failure": "You park across three bays.",
            "failure": "You scrape your saucer on a comet.",
            "critical_failure": "You come in upside down and the moth manager applauds politely.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conditions": {
                "experiences": ["been_galactic_services", "saucer_pilot"],
                "flags": ["item_saucer"],
            },
            "sets": {"place": "galactic_services", "flags": ["return_visit"]},
            "failure_sets": {"place": "galactic_services", "flags": ["return_visit"]},
        },
        {
            "label": "Just polish it",
            "description": "Gleaming.",
            "critical_success": "It glows with pride and you feel marvellous.",
            "success": "A lovely shine.",
            "mild_success": "Mostly shiny.",
            "mild_failure": "You miss a bit, a big bit.",
            "failure": "You polish off the number plate.",
            "critical_failure": "You lean on the launch button and have to chase it round the garden.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+XS", "stress": "-S"},
            "failure_effects": {"stress": "+XS"},
            "conditions": {"flags": ["item_saucer"]},
        },
    ],
}
