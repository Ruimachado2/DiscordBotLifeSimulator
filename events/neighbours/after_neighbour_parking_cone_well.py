# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_parking_cone [neighbours/parking_cone.py]: put_out_your_own_cone on a win (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_parking_cone, when "put_out_your_own_cone" went well.

EVENT = {
    "id": "after_neighbour_parking_cone_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_parking_cone",
        "option": "put_out_your_own_cone",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Cone Fever",
    "description": "You **bought a cone of your own**, and the cone business went rather your way. It has caught on: there are now cones up and down the street, and nobody can park anywhere.",
    "options": [
        {
            "label": "Call a cone summit",
            "description": "Clipboard and squash",
            "critical_success": "The street agrees a fair rota, stacks every cone and toasts you as the person who ended it.",
            "success": "A sensible plan is agreed over squash.",
            "mild_success": "They agree on weekdays only.",
            "mild_failure": "Each arrives carrying a cone and refuses to put it down.",
            "failure": "The summit splits into two factions by colour of cone.",
            "critical_failure": "Somebody cones you in. You're found at teatime.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_success": {"neighbours": "+1"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Hire out cones",
            "description": "There's money in this",
            "critical_success": "Demand is huge. You clear a splendid profit and retire from cones a legend.",
            "success": "A brisk little trade in orange.",
            "mild_success": "You make a few coins and lose a cone.",
            "mild_failure": "Nobody returns them.",
            "failure": "The market collapses when the shop has a sale.",
            "critical_failure": "The council confiscates the lot and fines you.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Collect them all",
            "description": "A midnight harvest",
            "critical_success": "By dawn the street is clear and grateful, and nobody knows its hero.",
            "success": "A tidy tower of cones and plenty of room to park.",
            "mild_success": "You get most, apart from one guarded by a man in slippers.",
            "mild_failure": "You're spotted wearing one as you sneak.",
            "failure": "The tower topples across the road.",
            "critical_failure": "A council officer catches you with eighteen cones and no explanation.",
            "effects": {"fitness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
    ],
}
