# The Rebel Phase

EVENT = {
    "id": "rebel_phase",
    "min_age": 16,
    "max_age": 18,
    "title": "The Rebel Phase",
    "description": (
        "Your parents just set a 10 p.m. curfew. Everyone else gets to "
        "stay out until midnight. It's not fair, and you're sick of "
        "being treated like a child.\n\n"
        "Tonight there's a concert across town."
    ),
    "options": [
        {
            "label": "Sneak out",
            "description": "What they don't know won't hurt them.",
            "success": "Best concert of your life, and you're back in bed before anyone notices.",
            "failure": "Your mum is waiting in the kitchen when you climb back in. Grounded.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": 8, "happiness": 6, "stress": 5}
        },
        {
            "label": "Argue for more freedom",
            "description": "Make your case like an adult.",
            "success": "Your parents are impressed and agree to a later curfew.",
            "failure": "The argument turns into a shouting match. Curfew is now 9 p.m.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": 6, "stress": -4}
        },
        {
            "label": "Dye your hair blue",
            "description": "If you can't go out, at least make a statement.",
            "success": "It looks amazing. Everyone at school wants to know who did it.",
            "failure": "It turns out green. Very, very green.",
            "checks": {"happiness": 1},
            "effects": {"happiness": 8, "social": 3}
        },
        {
            "label": "Follow the rules",
            "description": "Pick your battles.",
            "success": "Your parents notice and start trusting you more.",
            "failure": "You spend the night scrolling through everyone's concert videos.",
            "checks": {"stress": -1},
            "effects": {"stress": -3, "intelligence": 2}
        }
    ]
}
