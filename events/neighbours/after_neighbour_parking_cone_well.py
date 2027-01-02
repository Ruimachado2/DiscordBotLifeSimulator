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
    "description": "You **bought a traffic cone of your own**, and it worked rather well for you. Now everyone is doing it: there are cones all up and down the street, and nobody can park anywhere.",
    "options": [
        {
            "label": "Call a meeting about cones",
            "key": "call_a_cone_summit",
            "description": "Notes board and fruit squash",
            "critical_success": "The street agrees who parks when, stacks every cone and drinks a toast to you for ending it.",
            "success": "A sensible plan is agreed over squash.",
            "mild_success": "They agree on weekdays only.",
            "mild_failure": "Each arrives carrying a cone and refuses to put it down.",
            "failure": "The meeting splits into two groups by colour of cone.",
            "critical_failure": "Somebody cones you in. You're found at teatime.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "standing": {"critical_success": {"neighbours": "+1"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Hire out cones",
            "description": "There's money in this",
            "critical_success": "Lots of people want them. You make a very good profit and retire from cones as a hero.",
            "success": "A brisk little trade in orange.",
            "mild_success": "You make a few coins and lose a cone.",
            "mild_failure": "Nobody returns them.",
            "failure": "A shop has a sale and nobody wants to rent yours any more.",
            "critical_failure": "The council takes all your cones away and fines you.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Collect them all",
            "description": "Go out at midnight",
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
