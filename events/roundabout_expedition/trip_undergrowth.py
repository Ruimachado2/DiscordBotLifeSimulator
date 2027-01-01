# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   trip_crossing [roundabout_expedition/trip_crossing.py]: any option (next day)
# Always books:
#   trip_camp [roundabout_expedition/trip_camp.py]: any option (next day)
# --- End of story links ---

# Roundabout expedition, part five: lost in the green. What was packed
# opens options. Leads to trip_camp.

EVENT = {
    "id": "trip_undergrowth",
    "title": "The First Night",
    "description": "Ten steps in, you can't hear the traffic any more.\n\nTwenty steps in, the trees are older than the road. You've been walking since breakfast. By your reckoning you've crossed the roundabout three times.\n\nIt's getting dark. Something's rustling, and then it's politely not rustling.",
    "followup_only": True,
    "faction": None,
    "after": {
        "event": "trip_crossing",
    },
    "options": [
        {
            "label": "Follow the map",
            "description": "North is up. Probably.",
            "conditions": {
                "flags": [
                    "trip_map",
                ],
            },
            "critical_success": "You walk straight to a clearing with a dry log in it. The map calls it 'the nice bit', and it is.",
            "success": "Cone, stump, lost wheel trim. They're all here, all in order. Your spirits lift.",
            "mild_success": "You find the first landmark: a traffic cone with moss up to its middle.",
            "mild_failure": "You follow it to a place marked 'lunch', which it isn't. In a temper, you fold it wrong for good.",
            "failure": "A gust takes the map up into a tree, where it opens itself properly for the first time.",
            "critical_failure": "You follow the map all evening. You're standing on it when you notice that it's the A-road to Puddlecombe.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "easy",
            "effects": {
                "intelligence": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": 20,
            },
            "sets": {
                "flags": [
                    "trip_high_spirits",
                ],
            },
            "failure_sets": {
                "flags": [
                    "-trip_map",
                ],
            },
        },
        {
            "label": "Rope yourself to a tree",
            "description": "So that you'll know if you've gone round it.",
            "conditions": {
                "flags": [
                    "trip_rope",
                ],
            },
            "critical_success": "The rope goes slack, and then gives two friendly tugs from the other end. You choose to find it encouraging.",
            "success": "You go round in neat, widening rings. By dark you know where you've been, which is more than you did.",
            "mild_success": "It works. You go out thirty metres and come back, and out again, a bit to the left.",
            "mild_failure": "You reach the end of the rope, and it's in the only boggy bit. You let go of it to save your shoes.",
            "failure": "You've wound yourself in tightly from the ankles up. You have to cut your way out.",
            "critical_failure": "You follow the rope back to the tree, and it's a different tree. You leave the rope with it.",
            "checks": {
                "intelligence": 1,
                "fitness": 1,
            },
            "effects": {
                "intelligence": "+S",
                "fitness": "+S",
            },
            "failure_effects": {
                "stress": 20,
            },
            "sets": {
                "flags": [
                    "trip_high_spirits",
                ],
            },
            "failure_sets": {
                "flags": [
                    "-trip_rope",
                ],
            },
        },
        {
            "label": "Share out the sandwiches",
            "description": "Things look better after a sandwich.",
            "conditions": {
                "flags": [
                    "trip_sandwiches",
                ],
            },
            "critical_success": "You leave one crust on a stump, for manners. By morning there's an apple there instead.",
            "success": "You eat every one, sitting on a log, and tell each other's worst jokes. Or your own.",
            "mild_success": "You finish the last of them in the dark. It's a good, plain supper.",
            "mild_failure": "The egg ones went first, and they'd gone some time ago. You bury the rest.",
            "failure": "You put them down for one moment. There's just a neat square of paper left, folded.",
            "critical_failure": "You unwrap them, and something reaches out of the dark, very gently, and takes the lot.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "-trip_sandwiches",
                    "trip_high_spirits",
                ],
            },
            "failure_sets": {
                "flags": [
                    "-trip_sandwiches",
                ],
            },
        },
        {
            "label": "Let Gerald lead",
            "description": "He's got a very small torch.",
            "conditions": {
                "flags": [
                    "trip_with_gerald",
                ],
            },
            "critical_success": "Doors open for Gerald. You didn't know there were doors. You spend the night somewhere with a tiny fire and a tinier piano.",
            "success": "Gerald reads the moss, nods and has you in a dry hollow by nightfall.",
            "mild_success": "Gerald points left at each tree, and he's right about most of them.",
            "mild_failure": "Gerald's way is under everything. You do it on your stomach.",
            "failure": "Gerald stops to conduct some business with a vole. You're not introduced. It takes all night.",
            "critical_failure": "Gerald leads you to a hole. It's an excellent hole. It's his size. He says goodnight with his eyebrows and shuts it.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "easy",
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "trip_high_spirits",
                ],
            },
        },
        {
            "label": "Keep walking",
            "description": "It's a roundabout. It has to end.",
            "critical_success": "You walk until the trees thin out, and there's the moon, and under it a path. It's been swept.",
            "success": "You get into a sort of rhythm. The trees seem to budge up for you.",
            "mild_success": "You find a place to lie down that isn't all roots.",
            "mild_failure": "You walk until your feet give up, somewhere that's no different from anywhere else.",
            "failure": "You walk into a pond. You walk out of the pond. You walk into the pond.",
            "critical_failure": "You walk all night and in the morning you're at the arrow sign. The bus driver shakes his head at you.",
            "checks": {
                "fitness": 1,
                "stress": -1,
            },
            "effects": {
                "fitness": "+M",
            },
            "failure_effects": {
                "stress": 20,
                "health": -15,
            },
            "sets": {
                "flags": [
                    "trip_high_spirits",
                ],
            },
        },
        {
            "label": "Climb something and look",
            "description": "There's a tall one with a road sign grown into it.",
            "critical_success": "You see the middle, plain as a plate, and smoke going up from it in a thin, straight line. Somebody's got the kettle on.",
            "success": "From the top you can see it: a pale, flat circle in the very middle. You point at it. You're pointing at nothing by the time you're down, but you know.",
            "mild_success": "Leaves, leaves and one light, a long way in. A light's something.",
            "mild_failure": "You get halfway up. An owl moves along to let you past, and you can't face it.",
            "failure": "You get up, you see nothing, and you come down much faster.",
            "deadly": "Climbed a road sign that said Give Way",
            "critical_failure": "You climb the road sign. It says 'GIVE WAY', and it does. It gives way all the way down, with you underneath.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "fitness": "+L",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -20,
                "stress": 15,
            },
            "sets": {
                "flags": [
                    "trip_high_spirits",
                ],
            },
        },
    ],
}
