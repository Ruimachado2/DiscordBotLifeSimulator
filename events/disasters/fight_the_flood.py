# Dealing with a spreading flood (data/disasters.py).

EVENT = {
    "id": "disaster_fight_the_flood",
    "title": "The Water Is Rising",
    "description": (
        "The flood is still going. There's a duck in the hallway. You don't know where "
        "it came from. Your slippers floated off two days ago and you've seen them "
        "go past the window twice since.\n\n"
        "Every night you leave it, it'll get further."
    ),
    "conditions": {"flags": ["disaster_flood"]},
    "no_tokens": True,
    "options": [
        {
            "label": "Pay for an emergency plumber",
            "description": "The expensive kind, with a van and a pump.",
            "critical_success": "The plumber arrives with a pump the size of a car and the house is dry by teatime. She even rescues the slippers. The flood is over.",
            "success": "The pump works overnight. By morning, the flood is gone. The duck is not.",
            "mild_success": "The water goes down, slowly, and so does your bank balance. The flood is over.",
            "mild_failure": "The pump breaks. The plumber shrugs and charges you anyway. The water keeps rising.",
            "failure": "The plumber's van floats away. The water keeps rising.",
            "critical_failure": "The plumber floods the bathroom upstairs too, somehow. It's spreading.",
            "checks": {"social": 1},
            "effects": {"money": "-L", "stress": "-L"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-disaster_flood"]},
            "failure_sets": {"flags": ["spread_flood"]},
        },
        {
            "label": "Bail it out with a bucket",
            "description": "One bucket at a time. All night.",
            "critical_success": "You bail with superhuman speed. By dawn the floor is dry and your arms are enormous. The flood is over.",
            "success": "A long, wet night of bailing. But it's done. The flood is over.",
            "mild_success": "You bail until you drop. The water's mostly gone. Good enough: the flood is over.",
            "mild_failure": "You bail it out of the window. It comes back in through the door.",
            "failure": "You bail for hours. The water rises faster. It's spreading.",
            "critical_failure": "You slip and the bucket goes through the window. The water rises, and so does your temperature.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "stress": "-M"},
            "failure_effects": {"health": "-M"},
            "sets": {"flags": ["-disaster_flood"]},
            "failure_sets": {"flags": ["spread_flood"]},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Embrace the lake life",
            "description": "Buy a dinghy. Name the duck.",
            "critical_success": "You buy a dinghy, name the duck Captain, and row to the kettle. It's honestly lovely, and the water drains away on its own.",
            "success": "Life on the water is fun for a day, then the water drains away by itself. The flood is over.",
            "mild_success": "You row around the house until the water goes down. The flood is over.",
            "mild_failure": "The dinghy sinks. The water doesn't go anywhere.",
            "failure": "The duck takes the dinghy. The water keeps rising.",
            "critical_failure": "The duck brings friends. Lots of friends. The water rises.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-disaster_flood"]},
            "failure_sets": {"flags": ["spread_flood"]},
            "money_lost": {"mild_failure": "-XS", "critical_success": "-S"},
        },
    ],
}
