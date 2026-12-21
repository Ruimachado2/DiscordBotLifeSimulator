# Dealing with a spreading fire (data/disasters.py).

EVENT = {
    "id": "disaster_fight_the_fire",
    "title": "The Fire Is Spreading",
    "description": (
        "The fire hasn't gone out. If anything, it's settled in. It's eaten the toaster "
        "and it's looking hungrily at the sofa. Your smoke alarm has given up and is "
        "just quietly sobbing.\n\n"
        "Every night you leave it, it'll get further."
    ),
    "conditions": {"flags": ["disaster_fire"]},
    "no_tokens": True,
    "options": [
        {
            "label": "Call the fire brigade",
            "description": "It's what they're for. It'll cost you in callout fees and embarrassment.",
            "critical_success": "The fire brigade arrives in four minutes, puts it out in five and stays for tea. One of them is quite handsome. The fire is out.",
            "success": "The fire brigade puts it out and gives you a leaflet about chip pans. The fire is out.",
            "mild_success": "They put it out, after a lot of hosing. Everything's wet, but the fire is out.",
            "mild_failure": "The fire engine gets stuck behind a bin lorry. By the time it arrives, the fire has moved on.",
            "failure": "They put out the wrong house. Yours keeps burning.",
            "critical_failure": "The fire brigade arrives, and their hose has a hole in it. The fire spreads while they argue about it.",
            "checks": {"social": 1},
            "effects": {"money": "-M", "stress": "-L"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-disaster_fire"], "rep": {"council": "+1"}},
            "failure_sets": {"flags": ["spread_fire"]},
        },
        {
            "label": "Fight it yourself with the garden hose",
            "description": "Brave. Possibly stupid.",
            "critical_success": "You put it out single-handed, like a hero in a film. The neighbours cheer. The fire is out.",
            "success": "After a long, smoky battle, you win. The fire is out. You smell like a bonfire for a week.",
            "mild_success": "You get it out, losing your eyebrows in the process. The fire is out.",
            "mild_failure": "The hose isn't long enough. The fire spreads while you look for an extension.",
            "failure": "The hose pops off the tap. You stand there squirting nothing as it spreads.",
            "critical_failure": "You get far too close. The fire spreads, and you need a long lie-down in hospital.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"health": "-L"},
            "sets": {"flags": ["-disaster_fire"]},
            "failure_sets": {"flags": ["spread_fire"]},
            "deadly": "Fought a house fire with a garden hose",
        },
        {
            "label": "Let it burn out on its own",
            "description": "Everything burns out eventually.",
            "critical_success": "It runs out of things it likes and goes out by itself. A lucky escape.",
            "success": "The fire gets bored of the damp walls and dies down. It's out, for now.",
            "mild_success": "It smoulders out overnight. It's out, just about.",
            "mild_failure": "It does not burn out. It burns on.",
            "failure": "It finds the gas meter. It does not burn out.",
            "critical_failure": "It finds the fireworks you were saving for bonfire night.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
            "sets": {"flags": ["-disaster_fire"]},
            "failure_sets": {"flags": ["spread_fire"]},
        },
    ],
}
