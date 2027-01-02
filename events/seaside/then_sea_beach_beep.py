# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_sea_beach_beep [seaside/after_sea_beach_beep.py]: bury_a_decoy on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_sea_beach_beep, when "bury_a_decoy" went well.

EVENT = {
    "id": "then_sea_beach_beep",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_sea_beach_beep",
        "option": "bury_a_decoy",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "X Marks Your Patch",
    "description": "The man with the big detector **dug up the decoy you buried**, and he has been thinking about it ever since. A sandy envelope arrives: a treasure map, drawn by him, with your name on it.",
    "options": [
        {
            "label": "Follow the map",
            "description": "It's probably a trick",
            "critical_success": "At the X is a tin of old coins and a note saying 'Truce'. A dealer pays well for the coins.",
            "success": "At the X is a flask of tea, still warm, and him looking shy.",
            "mild_success": "At the X is a rubber duck wearing a tiny sign: 'Ha'.",
            "mild_failure": "The X is where the tide comes in.",
            "failure": "You dig for an hour and find your own decoy, returned.",
            "critical_failure": "You dig so deep that the beach warden fines you for the hole.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Draw him one back",
            "description": "Two can play",
            "critical_success": "Your map is so cunning that he spends a blissful day on it and declares you the finest foe he's had.",
            "success": "He follows it all the way to the chip shop and buys you a portion.",
            "mild_success": "He follows most of it and gets bored by the beach walls.",
            "mild_failure": "He solves it from his deckchair without standing up.",
            "failure": "You mix up the places on your map and send him into the lifeboat station.",
            "critical_failure": "He frames your map over the original and submits a better one, daily.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Give him the map back",
            "description": "You're a grown-up about this",
            "critical_success": "He is so disappointed, then so grateful, that he lets you have a go with the big detector. It's marvellous.",
            "success": "He nods, pockets it and offers you a mint.",
            "mild_success": "He takes it back and says 'Suit yourself'.",
            "mild_failure": "He looks so hurt that you feel like a monster.",
            "failure": "He insists and walks you to the X himself, at length.",
            "critical_failure": "He cries into the big detector and it goes off for an hour.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
