# Chef Florian Scorch Needs You

EVENT = {
    "id": "celeb_chef_kitchen",
    "min_age": 16,
    "max_age": 100,
    "title": "Chef Florian Scorch Needs You",
    "description": (
        "You wander into the wrong door looking for a toilet and end up "
        "in the kitchen of furious celebrity chef Florian Scorch, live "
        "on his TV show 'Hot Pan Panic'.\n\n"
        "He shoves an apron at you, points at a live lobster and a "
        "blowtorch, and screams that the judges arrive in five minutes."
    ),
    "options": [
        {
            "label": "Cook something incredible",
            "description": "Wing it with total confidence.",
            "success": "You make cheese on toast with a garnish of one leaf. The judges call it 'brave, honest, revolutionary'. Florian weeps and offers you a restaurant.",
            "failure": "The blowtorch sets off every sprinkler in the building. Florian, soaking wet, whispers 'that's it, that's the show' and names the episode after you.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"money": 12, "happiness": 8, "social": 6}
        },
        {
            "label": "Free the lobster",
            "description": "He has a name now. It's Lionel.",
            "success": "You sprint Lionel to the river live on air. The nation cheers. Lionel becomes the show's new mascot and you its official lobster liaison.",
            "failure": "Lionel does not want to be freed. Lionel wants to fight. Lionel pinches your nose for the entire ad break.",
            "checks": {"health": 1},
            "effects": {"happiness": 10, "social": 8}
        },
        {
            "label": "Out-shout Florian",
            "description": "Fight fire with louder fire.",
            "success": "You shout so loudly that Florian is stunned into a calm, polite man. He thanks you for curing him. Ratings triple.",
            "failure": "Florian shouts louder. You shout louder. You both lose your voices and finish the show using a whiteboard. It's somehow nominated for an award.",
            "checks": {"social": 1, "health": 1},
            "effects": {"social": 10, "happiness": 6, "stress": -4}
        },
        {
            "label": "Find the toilet",
            "description": "You came here for one thing.",
            "success": "You calmly walk off set and find the toilet. Relief. Peace. A viewer poll names you 'the most relatable person on TV'.",
            "failure": "The door you open is the walk-in freezer. You're found two hours later next to a frozen trifle, which you've named Steve.",
            "checks": {"stress": -1},
            "effects": {"stress": -10, "health": 4}
        }
    ]
}
