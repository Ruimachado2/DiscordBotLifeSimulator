# SandwichCon
# Follow-up to The Prophecy of the Soggy Sandwich.

EVENT = {
    "id": "net_sandwich_convention",
    "min_age": 16,
    "max_age": 100,
    "requires": ["net_post_cult"],
    "weight": 2,
    "once": True,
    "title": "SandwichCon",
    "description": (
        "The Sandwichites never went away. They've rented a conference "
        "centre for the first annual SandwichCon, and you are the "
        "keynote speaker whether you like it or not.\n\n"
        "There's a 12-metre baguette statue of you in the lobby. It has "
        "your face. It does not have your nose quite right."
    ),
    "options": [
        {
            "label": "Give the keynote",
            "description": "Twenty minutes on the meaning of bread.",
            "success": "Your speech, 'Lettuce Begin', gets a ten-minute standing ovation. Someone tattoos your quote on their arm, spelled correctly.",
            "failure": "You accidentally reveal you prefer wraps. Gasps. A man faints. The baguette statue is quietly turned to face the wall.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": 12, "happiness": 10, "stress": -3}
        },
        {
            "label": "Run the merch stand",
            "description": "Holy relics, £20 each.",
            "success": "You sell 4,000 'The Sandwich Knows' tote bags and sign crusts for a queue that loops the building twice.",
            "failure": "You price everything in pence by mistake. You sell out in eight minutes and make £11.",
            "checks": {"intelligence": 1, "money": 1},
            "effects": {"money": 15, "social": 4}
        },
        {
            "label": "Hide inside the statue",
            "description": "The baguette is hollow. Probably.",
            "success": "You watch the whole convention through the baguette's eyes, eat the walls when peckish, and have a lovely day.",
            "failure": "A seagull gets in through the nostril. You burst out mid-ceremony, covered in feathers. They call it The Second Coming.",
            "checks": {"health": 1},
            "effects": {"stress": -8, "happiness": 6}
        },
        {
            "label": "Announce a new prophecy",
            "description": "Season two of the sandwich saga.",
            "success": "You declare 'the soup is coming'. The room erupts. A soup company offers you a seven-figure sponsorship.",
            "failure": "A rival prophet in the crowd declares 'the soup is NOT coming'. The schism lasts nine hours and involves a food fight.",
            "conditions": {"social": {"min": 50}},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": 12, "happiness": 8, "social": 6}
        }
    ]
}
