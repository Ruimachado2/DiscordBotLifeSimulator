# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   faction_vampire_night_bus [factions/vampire_night_bus.py]: help_him_find_his_stop on a win (in 4 to 12 days)
# --- End of story links ---

# The lost vampire from the night bus says thank you.

EVENT = {
    "id": "faction_castle_thank_you",
    "title": "A Parcel from the Castle",
    "description": "A bat drops a parcel on your step. Inside: a dusty bottle, a timetable for a bus route that stopped in 1958 and a card in curling letters. 'For my guide. Might you explain the buses once more? I am outside.' He is outside.",
    "faction": "vampires",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": {
        "event": "faction_vampire_night_bus",
        "option": "help_him_find_his_stop",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "options": [
        {
            "label": "Give him a proper bus lesson",
            "description": "With diagrams.",
            "critical_success": "He masters changing buses by midnight and is so overjoyed that he names you Friend of the Castle in front of the whole night.",
            "success": "A long, pleasant night at the bus shelter. He gets his first day pass and frames it.",
            "mild_success": "He grasps the number 9 and nothing else.",
            "mild_failure": "You explain contactless and lose him completely.",
            "failure": "He boards the wrong bus at dawn and you have to sprint after him with a blanket.",
            "critical_failure": "He bites the ticket machine.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Share the bottle",
            "description": "It's very old.",
            "critical_success": "It's a sweet drink made in 1743 and it tastes of blackberries and candlelight. You feel marvellous for days.",
            "success": "It's rich, strange and lovely. He tells you about the old town until it's nearly light.",
            "mild_success": "It has gone to vinegar. You both sip politely.",
            "mild_failure": "It turns your tongue black.",
            "failure": "It was not for drinking. It was for polishing coffins.",
            "critical_failure": "You wake up on the castle floor wearing his spare cape.",
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"health": -20},
            "checks": {"health": 1},
        },
        {
            "label": "Send him home with a map",
            "description": "Through the letterbox.",
            "critical_success": "He follows it perfectly and sends back a pouch of old silver for the best map he has ever owned.",
            "success": "He bows to the letterbox and sets off.",
            "mild_success": "He reads it upside down, then works it out.",
            "mild_failure": "He posts it back with corrections from 1801.",
            "failure": "He stands there until it's nearly sunrise, looking hurt.",
            "critical_failure": "He takes it as a map to your bedroom window.",
            "effects": {"money": "+S", "stress": "-M"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Don't answer the door",
            "description": "He can't come in uninvited.",
            "critical_success": "He waits, sighs, and leaves a second, better bottle for the neighbour who 'would not have left him standing'. She shares it with you.",
            "success": "He leaves at dawn. The timetable makes a fine bookmark.",
            "mild_success": "He calls through the letterbox about fare zones for an hour.",
            "mild_failure": "He takes it personally.",
            "failure": "He sings. All night.",
            "critical_failure": "You say 'come back later' through the door. That counts as an invitation.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"vampires": "-1"}},
        },
    ],
}
