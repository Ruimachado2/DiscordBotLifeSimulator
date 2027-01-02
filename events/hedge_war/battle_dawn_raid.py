# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   battle_arsenal [hedge_war/battle_arsenal.py]: any option (next day)
# Always books:
#   battle_gnome_night [hedge_war/battle_gnome_night.py]: any option (next day), if its conditions hold
# --- End of story links ---

# The War of the Wheelie Bins, part five: the character raids the
# Committee. A success may bring home a trophy (battle_trophy).

EVENT = {
    "id": "battle_dawn_raid",
    "title": "The Dawn Raid",
    "description": "Five in the morning. The Committee's headquarters is Mr Pemberton's garage, and the door's been left open a little. Inside are the map, the tea urn and, on a velvet cushion, the Golden Tape Measure: the one he uses on hedges. Without it, they say, he's only a man.",
    "faction": "neighbours",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "conditions": {
        "form": "human",
    },
    "after": [
        {
            "event": "battle_arsenal",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Take the Golden Tape Measure",
            "description": "In, grab, out.",
            "critical_success": "You take the Tape and leave a note on the cushion that says 'Noted'. It's the cruellest thing this street has ever seen.",
            "success": "You're in and out before the urn's noticed. The Tape is yours.",
            "mild_success": "You've got it. You lose a slipper on the way, but you've got it.",
            "mild_failure": "You get your hand on it, the urn gurgles and you flee with a tea cosy.",
            "failure": "The garage door comes down on your shirt. He finds you at seven with his tea.",
            "critical_failure": "The tape unrolls as you run. He follows it to your door and pulls you back.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": 20,
            },
            "sets": {
                "flags": [
                    "battle_trophy",
                ],
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "battle_armour",
                        ],
                    },
                    "success": "In your battle kit you fear nothing. You're in and out, and somehow nobody wakes. The Tape is yours.",
                },
            ],
        },
        {
            "label": "Swap round all their bin lids",
            "description": "Green on black. Black on blue. Chaos.",
            "critical_success": "The bin men refuse the entire street, except you. The Committee is in ruins until lunch.",
            "success": "Not one lid matches. The Committee spends the day in an emergency meeting.",
            "mild_success": "Half the street puts glass in with the grass. It'll do nicely.",
            "mild_failure": "You manage four before the urn light comes on.",
            "failure": "A lid slips. Then thirty lids slip. Windows go up all the way down the road.",
            "critical_failure": "You swap them all, and then remember that one of them's yours and it's collection day.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
                "social": "-S",
            },
        },
        {
            "label": "Soak the war map",
            "description": "No map, no war.",
            "critical_success": "The map washes clean except for your house, which now has a tiny crown on it. Nobody can explain it.",
            "success": "The map turns to porridge. It was his only one.",
            "mild_success": "His red circles run into one big blob. He'll have to start again.",
            "mild_failure": "You smudge one corner. They've lost the post office.",
            "failure": "The map's laminated, of course it is. The water goes into your shoes.",
            "critical_failure": "You trip the sprinkler on your own way in. The map is laminated. You aren't.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "battle_hose",
                        ],
                    },
                    "success": "Your hose battery reaches under the door from your own side of the road. The map turns to porridge and you never left the step.",
                },
            ],
        },
        {
            "label": "Just have a look and count brooms",
            "description": "Knowing is half the battle.",
            "critical_success": "You learn the lot, down to who's only there for the biscuits. You go home laughing.",
            "success": "You note every broom and the time of the tea break. That's useful.",
            "mild_success": "Twelve brooms, two lids and a kite. You slip home.",
            "mild_failure": "You count nineteen brooms, or one broom very often.",
            "failure": "You climb the fence for a better view and it gives way.",
            "critical_failure": "You count brooms aloud. He counts them with you, from behind.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "easy",
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
