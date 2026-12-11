# The Accidental Parade

EVENT = {
    "id": "travel_accidental_parade",
    "min_age": 16,
    "max_age": 100,
    "title": "The Accidental Parade",
    "description": (
        "Lost in a foreign city, you turn a corner and walk straight "
        "into the middle of the annual Festival of the Holy Marrow. "
        "The crowd roars. Someone puts a sash on you.\n\n"
        "You are now, apparently, at the front of the parade, directly "
        "behind a six-metre papier-mâché vegetable."
    ),
    "options": [
        {
            "label": "Wave like royalty",
            "description": "Commit fully to whatever this is.",
            "success": "The crowd adores you. By the end of the route you have been crowned Marrow Monarch and given the key to the city. It's a big wooden marrow.",
            "failure": "You wave so enthusiastically that you knock the head off the papier-mâché marrow. A silence falls. Old women weep.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": 12, "happiness": 8}
        },
        {
            "label": "Do a dance routine",
            "description": "You know about four moves. Use them all.",
            "success": "Your interpretive 'dance of the hungry gardener' goes viral. The festival makes it the official dance. Children learn it in schools.",
            "failure": "You pull a muscle in the first ten seconds and finish the parade being carried on the float, propped up next to the marrow like a second, sadder vegetable.",
            "checks": {"health": 1},
            "effects": {"happiness": 10, "health": 5, "social": 5, "stress": 3}
        },
        {
            "label": "Quietly slip away",
            "description": "Duck down a side street when no one's looking.",
            "success": "You slip away unnoticed and find your hotel. Also a really nice ice cream shop.",
            "failure": "The crowd thinks you are part of the act and follows you. The parade now goes through a launderette, a car park and your hotel lobby.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"stress": -8, "happiness": 4}
        },
        {
            "label": "Sell the sash online",
            "description": "It looks official. It must be worth something.",
            "success": "The sash turns out to be a 300-year-old ceremonial relic. A collector pays a fortune for it, then gives it back to the festival with a nice note.",
            "failure": "The sash is from a pound shop. The festival committee finds your listing and bans you from all future vegetable-based celebrations.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"money": 12, "happiness": 4}
        }
    ]
}
