# Ribbons

EVENT = {
    "id": "fete_maypole",
    "stages": ["senior"],
    "title": "Ribbons",
    "description": "The maypole dance needs one more dancer, and the school has asked for 'someone experienced'. You've seen it done. Once. From a bus.",
    "options": [
        {
            "label": "Take a ribbon",
            "description": "Skip with dignity.",
            "critical_success": "You dance like an angel, and the children want you back every year.",
            "success": "A very respectable dance.",
            "mild_success": "You keep up, more or less.",
            "mild_failure": "You go the wrong way once.",
            "failure": "You tie the headteacher to the pole.",
            "critical_failure": "The pole comes down, gently, on the tea urn.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Call the steps",
            "description": "Shout from a chair.",
            "critical_success": "Your calling is so clear that the pattern comes out perfect for the first time in decades.",
            "success": "The dance holds together.",
            "mild_success": "It holds together loosely.",
            "mild_failure": "You call left and mean right.",
            "failure": "The children ignore you.",
            "critical_failure": "Your instructions make a knot that nobody can ever undo. It has to be cut.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["quirk_who_was_that"]},
                    "success": "Whatever happens, you stay calm, and the dance doesn't fall apart.",
                }
            ],
            "critical_failure_effects": {"social": -25},
        },
        {
            "label": "Play the accordion for it",
            "description": "Or something like it.",
            "critical_success": "There's dancing in the car park, and a hat full of coins for the musician.",
            "success": "A jolly tune.",
            "mild_success": "A tune, of a sort.",
            "mild_failure": "You only know the one song, and it's slow.",
            "failure": "The accordion tears open.",
            "critical_failure": "The music sends a pony through the bunting.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
