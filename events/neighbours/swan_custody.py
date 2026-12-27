# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_standoff [street_war/war_standoff.py]: any option (in 8 to 18 days)
# --- End of story links ---

# After the standoff: both sides still claim the topiary swan.

EVENT = {
    "id": "neighbour_swan_custody",
    "title": "The Swan Needs a Trim",
    "conditions": {
        "flags": [
            "war_standoff",
        ],
    },
    "after": {
        "event": "war_standoff",
        "in_days": [
            8,
            18,
        ],
    },
    "description": "The swan on its halfway plinth has grown shaggy. Neither side will trim it, because trimming it would be claiming it, and neither side will let the other. Two notes come through your door, one in biro and one in light. Both say: 'YOU do it.'",
    "options": [
        {
            "label": "Trim it exactly down the middle",
            "description": "Scrupulously neutral.",
            "critical_failure": "You behead the swan. For one beautiful moment both sides are united, against you.",
            "failure": "Your halves don't match. Both sides claim they got the worse one.",
            "mild_failure": "It looks like a swan that has had a difficult year.",
            "mild_success": "Tidy and fair. Nobody complains, which round here is applause.",
            "success": "So fair that both sides come out to admire it, and nod at each other.",
            "critical_success": "They shake hands over the plinth, all five of them, and the war is finally, properly done with.",
            "checks": {
                "intelligence": 1,
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Turn it into a goose",
            "description": "Change the subject.",
            "critical_failure": "Real geese arrive to inspect the likeness and they are not pleased.",
            "failure": "It's neither swan nor goose. Mr Pemberton needs a sit down.",
            "mild_failure": "Both sides argue about what it is, which is at least a new argument.",
            "mild_success": "A passable goose. The custody claim is quietly dropped.",
            "success": "It's such a good goose that both sides disown it with relief.",
            "critical_success": "A real goose salutes it and a small bag of coins appears on the plinth.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+S",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {"critical_failure": {"geese": "-1"}, "critical_success": {"geese": "+1"}},
        },
        {
            "label": "Refuse, and post both notes back",
            "description": "You've done your bit.",
            "critical_failure": "You post them to the wrong sides. Each reads the other's. It's a long night.",
            "failure": "Both sides now send notes about you.",
            "mild_failure": "A third note arrives: 'Please?' in two handwritings.",
            "mild_success": "They work out a rota between themselves, eventually.",
            "success": "Without you in the middle, they have to talk. It goes better than anyone feared.",
            "critical_success": "They're so grateful you stayed out of it that each sends you a hamper.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
                "social": "-S",
            },
        },
    ],
    "once": True,
}
