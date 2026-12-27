# The Hosepipe Ban

EVENT = {
    "id": "allot_hosepipe_ban",
    "title": "The Great Hosepipe Ban",
    "description": (
        "You are minding someone's allotment tomatoes, they are wilting and there is a hosepipe ban. "
        "The neighbours are watching, and somewhere a man from the council is crouching in a hedge."
    ),
    "options": [
        {
            "label": "Carry water by hand",
            "description": "Two cans, forty trips.",
            "critical_success": "You save every plot on the row and are hailed as the Water Carrier of the North Path.",
            "success": "The tomatoes live and your arms are magnificent.",
            "mild_success": "You save the tomatoes. The lettuces are a memory.",
            "mild_failure": "Most of the water ends up in your shoes.",
            "failure": "The cans are heavy, the sun is hot and the tomatoes die anyway.",
            "critical_failure": "You faint into the water butt and have to be fished out by strangers.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Sneak out the hose at midnight",
            "description": "What the hedge can't see.",
            "critical_success": "A flawless night operation. Your tomatoes are suspiciously glorious and no one can prove a thing.",
            "success": "A quick squirt, a quick coil, a clean getaway.",
            "mild_success": "You water half before a light comes on and you flee.",
            "mild_failure": "The hose kinks, then unkinks into your face.",
            "failure": "The man in the hedge was real. He has a torch and a fixed penalty.",
            "critical_failure": "The hose gets loose and floods the council man, his hedge and his sandwiches. He sends you the bill.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Do a rain dance",
            "description": "No bylaw against it.",
            "critical_success": "It pours for an hour, on the allotments only. You are invited to every plot in town.",
            "success": "A light drizzle arrives and you take all the credit.",
            "mild_success": "One cloud, one drop, on the right plant.",
            "mild_failure": "No rain, but a small crowd and some polite clapping.",
            "failure": "The sun comes out harder, as if to make a point.",
            "critical_failure": "Hail. Only on your plot, and only on the good bits.",
            "checks": {"happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
        },
    ],
}
