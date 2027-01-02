# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   trip_crew [roundabout_expedition/trip_crew.py]: any option (next day)
# Always books:
#   trip_crossing [roundabout_expedition/trip_crossing.py]: any option (next day)
# --- End of story links ---

# Roundabout expedition, part three: food (trip_sandwiches) or a map
# (trip_map) or a rope (trip_rope). Leads to trip_crossing.

EVENT = {
    "id": "trip_supplies",
    "title": "Packing for Two Hundred Metres",
    "description": "You lay everything out on the kitchen floor. It's two hundred metres to the middle, according to the council. The council also says that it measured in 1961 and 'it may have grown'.\n\nYou can't carry it all. What matters most?",
    "followup_only": True,
    "faction": None,
    "after": {
        "event": "trip_crew",
    },
    "options": [
        {
            "label": "Sandwiches. Lots of sandwiches",
            "description": "Explorers need cheese and pickle.",
            "critical_success": "You make the best sandwiches of your life. You'd follow you anywhere.",
            "success": "Two dozen, wrapped in paper and labelled by day. You feel ready for anything, within reason.",
            "mild_success": "There's enough. Some are egg, and those will have to go first.",
            "mild_failure": "You eat them while you wait for the rain to stop. It hadn't been raining for long.",
            "failure": "You sit on the bag. It's one sandwich now, and it's mostly bag.",
            "critical_failure": "You make forty rounds and take them with you on the bus to get crisps. You come home with the crisps.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "-S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
            "sets": {
                "flags": [
                    "trip_sandwiches",
                ],
            },
        },
        {
            "label": "A map from the library",
            "description": "There's only one. It's in a drawer.",
            "critical_success": "It's beautiful. On the back, somebody has written where not to stand.",
            "success": "It's hand-drawn and careful, with a small cross in the middle and the word 'sorry'.",
            "mild_success": "It's an old photocopy with a round coffee stain. The stain might be the roundabout.",
            "mild_failure": "You're given the map. You unfold it once. It'll never fold back, and until it does, you can't use it as a map.",
            "failure": "The librarian whispers that somebody has borrowed it. They borrowed it in 1983.",
            "critical_failure": "The map is a tea towel. You've signed for a tea towel.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "trip_map",
                ],
            },
        },
        {
            "label": "The washing line",
            "description": "Every good expedition has a rope.",
            "critical_success": "You coil it in one throw. Something in your family has been waiting for this.",
            "success": "Thirty good metres, coiled over one shoulder. You look at yourself in the oven door for some time.",
            "mild_success": "It's a rope if you say it is.",
            "mild_failure": "You've tied yourself to the door. By the time you're out the rope is mostly knots.",
            "failure": "It's still got your pants on it. You try to pull them off, and the line snaps.",
            "critical_failure": "You untie the washing line. It was holding up more than washing. The fence is down.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "trip_rope",
                ],
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Travel light",
            "description": "A coat, a pencil and hope.",
            "critical_success": "You feel you could walk to the sea, or at least to the big Tesco. It'll see you through the first night.",
            "success": "You walk with big, proud steps. You haven't done that for years.",
            "mild_success": "There's nothing to carry, and nothing to drop.",
            "mild_failure": "You pat your pockets all the way there. It isn't restful.",
            "failure": "You travel so light that you feel you've forgotten something. You go back four times.",
            "critical_failure": "You leave the coat, the pencil and, it turns out, your keys.",
            "checks": {
                "happiness": 1,
                "fitness": 1,
            },
            "effects": {
                "stress": "-S",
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
    ],
}
