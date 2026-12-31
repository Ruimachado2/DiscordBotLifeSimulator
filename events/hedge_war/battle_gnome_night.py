# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   battle_dawn_raid [hedge_war/battle_dawn_raid.py]: any option (next day)
# Always books:
#   battle_leak [hedge_war/battle_leak.py]: any option (next day), if its conditions hold
# --- End of story links ---

# The War of the Wheelie Bins, part six: the Committee raids back.

EVENT = {
    "id": "battle_gnome_night",
    "title": "The Night of the Gnomes",
    "description": "You wake at midnight to a scraping noise. There are gnomes on your front path. There are gnomes on your step, on your wall and along your windowsill, all facing in. Some have brought smaller gnomes.\n\nSomewhere in the dark, the Committee is wheeling up another barrow.",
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
            "event": "battle_dawn_raid",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Charge out in your pyjamas",
            "description": "Shout first. Think later.",
            "critical_success": "You come out roaring with a lid and a slipper, and grown adults hide in a skip.",
            "success": "They flee, abandoning the barrow. It's yours now, and so are the gnomes.",
            "mild_success": "They scatter, leaving half a barrow-load undelivered.",
            "mild_failure": "You chase a barrow to the corner and lose it. The gnomes remain.",
            "failure": "You run out, the door shuts behind you, and you spend the night among them.",
            "critical_failure": "You step on a fishing gnome in bare feet. The Committee hears a new word.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "battle_armour",
                        ],
                    },
                    "success": "You go out in full battle kit. In the moonlight it's terrifying. They abandon the barrow and at least one shoe.",
                },
            ],
        },
        {
            "label": "March the gnomes back over",
            "description": "Every last one, to their owners' doorsteps.",
            "critical_success": "You arrange them on his lawn in the shape of your own initials. He's speechless until noon.",
            "success": "Each one's back on its owner's step, facing in. The street wakes up unsettled.",
            "mild_success": "They're all gone by four. You can barely stand, but they'll wake to them.",
            "mild_failure": "You return nine gnomes and keep finding more.",
            "failure": "You get the addresses muddled and deliver eight gnomes to the fire station.",
            "critical_failure": "You drop somebody's great favourite. It doesn't matter whose it was. It matters now.",
            "checks": {
                "fitness": 1,
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Get Maurice to make them vanish",
            "description": "What could go wrong, apart from everything?",
            "critical_success": "They vanish, and reappear in the Committee's garage, sitting round the map in chairs.",
            "success": "They vanish, all but one, who seems to have refused.",
            "mild_success": "Half of them vanish. He doesn't say where to, and you don't ask.",
            "mild_failure": "One gnome vanishes. Maurice is thrilled with it.",
            "failure": "The gnomes stay and your doormat goes.",
            "critical_failure": "The gnomes double. Maurice takes a bow.",
            "conditions": {
                "flags": [
                    "battle_ally_maurice",
                ],
            },
            "difficulty": "easy",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Pull the curtains and sit it out",
            "description": "Gnomes can't hurt you. Probably.",
            "critical_success": "You sleep so well that you wake up, open the door and sell the lot to a man with a van.",
            "success": "You sleep like a log, and the Committee's furious that you didn't mind.",
            "mild_success": "You get some sleep, and in the morning they're only gnomes.",
            "mild_failure": "You doze, badly, dreaming of little hats.",
            "failure": "You lie awake counting barrows.",
            "critical_failure": "You peep once. All of them have moved closer. You don't sleep again.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
    ],
}
