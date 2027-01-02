# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   allot_shed_orangery [allotments/shed_orangery.py]: explore_the_corridor on a win (in 5 to 12 days)
# --- End of story links ---

# Roomier Than It Looks

EVENT = {
    "id": "allot_roomy_shed",
    "title": "Bigger Than It Looks",
    "description": (
        "A plot holder asks you to fetch a trowel from their shed. The shed is six feet wide on the outside. "
        "Inside, you can see a corridor, a hat stand and what may be a distant conservatory."
    ),
    "options": [
        {
            "label": "Explore the corridor",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_shed_orangery",
                                "option": "water_every_tree",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The orange trees rustle hello, and somebody among them passes you the trowel.",
                    "failure": "You go to see the orange trees, lose track, and come out three hours later with no trowel.",
                },
            ],
            "description": "Just a little way.",
            "critical_success": "You stroll through an orangery in full summer and come out refreshed, pocketing a very fine peach.",
            "success": "A pleasant walk, a warm breeze and, eventually, the trowel.",
            "mild_success": "You find a trowel. It is an extremely old one and nobody minds.",
            "mild_failure": "Every door leads to the same hat stand.",
            "failure": "You come out three hours later with no trowel and a strong need to sit down.",
            "critical_failure": "You come out wearing a hat you did not go in with, and something seems to be watching it.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "intelligence": "+S"},
            "failure_effects": {"stress": 20},
            "critical_success_sets": {"flags": ["mood_inspired"]},
        },
        {
            "label": "Reach in with a rake",
            "description": "Feet firmly on the path.",
            "critical_success": "You hook the trowel and a tin of toffees. Both are appreciated.",
            "success": "You drag out the trowel without stepping through the door. Wise.",
            "mild_success": "You drag out a trowel and a single slipper.",
            "mild_failure": "The rake is taken gently from your hands. You do not get it back for a very long time.",
            "failure": "Something tugs the other end and you sit down hard on the path.",
            "critical_failure": "The door shuts on the rake, then the whole shed looks offended.",
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
        },
        {
            "label": "Say there was no trowel",
            "description": "Some doors are best left alone.",
            "critical_success": "They nod slowly, respect you enormously and give you their spare strawberries.",
            "success": "They say 'very sensible' and put the kettle on.",
            "mild_success": "They believe you, more or less.",
            "mild_failure": "They go in to check and you wait an awkward age.",
            "failure": "The trowel is plainly visible from where you stand.",
            "critical_failure": "The shed spits the trowel out at your feet, to make a point.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+S"},
        },
    ],
}
