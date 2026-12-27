# Rhubarb Over the Line

EVENT = {
    "id": "allot_rhubarb",
    "faction": "neighbours",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Rhubarb Over the Line",
    "conditions": {"cast": {"neighbour": "met"}},
    "description": (
        "You are minding an allotment plot when {neighbour} turns up with a tape measure. Some rhubarb "
        "has crossed from that plot into the next, and there is now a question of whose it is."
    ),
    "options": [
        {
            "label": "Share it fifty-fifty",
            "conduct": "kind",
            "description": "Cut it down the middle.",
            "critical_success": "You bake a crumble together and {neighbour} declares it the finest peace in years.",
            "success": "The rhubarb is divided fairly and both of you go home pink-armed and content.",
            "mild_success": "A deal of sorts. {neighbour} gets the good sticks.",
            "mild_failure": "You spend an hour arguing about where the middle is.",
            "failure": "{neighbour} says halves are for quitters and takes the lot.",
            "critical_failure": "The rhubarb is cut wrong and {neighbour} speaks of it to the whole street.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "sets": {"cast": {"neighbour": "+1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Move the boundary string",
            "description": "Only a few inches. At night.",
            "critical_success": "You move it so subtly that {neighbour} apologises to you.",
            "success": "The rhubarb is now, undeniably, yours.",
            "mild_success": "You gain the rhubarb but lose some onions to the other side.",
            "mild_failure": "You trip on the string and have to retie the whole row in the dark.",
            "failure": "{neighbour} had photographs of the original string.",
            "critical_failure": "You are caught mid-nudge by a torch, a tape measure and the entire committee.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "sets": {"flags": ["mood_smug"]},
            "failure_sets": {"cast": {"neighbour": "-2"}, "rep": {"neighbours": "-1"}},
        },
        {
            "label": "Concede gracefully",
            "description": "It's only rhubarb.",
            "critical_success": "{neighbour} is so moved that a jar of the best jam appears every week.",
            "success": "You give it up with a smile and feel enormous inside.",
            "mild_success": "You give it up and only mention it twice.",
            "mild_failure": "{neighbour} assumes you are up to something.",
            "failure": "{neighbour} takes this as a sign that the runner beans are also up for grabs.",
            "critical_failure": "Somehow you have conceded the whole plot. There was a form.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "sets": {"cast": {"neighbour": "+1"}},
        },
    ],
}
