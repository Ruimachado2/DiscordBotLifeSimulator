# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_dog_walker_circle [the_park/dog_walker_circle.py]: join_the_gossip on a win (in 5 to 12 days)
# --- End of story links ---

# The dog walkers want a judge.

EVENT = {
    "id": "park_oak_ruling",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Circle Needs a Ruling",
    "after": {
        "event": "park_dog_walker_circle",
        "option": "join_the_gossip",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "description": "The dog walkers have called you back to the big oak. Since you fitted in so well, they want you to settle it: whose spaniel dug up the bowling green? Both owners are watching you closely.",
    "options": [
        {
            "label": "Examine the paws",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "park_small_book_review",
                                "option": "volunteer_to_patrol_the_pond",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The circle has heard you patrol the pond for the keeper. Your ruling on the mud is accepted at once.",
                    "failure": "You accuse a whippet. Someone says this is what comes of giving people patrols.",
                },
            ],
            "description": "Evidence first.",
            "critical_success": "Green grass on the back left paw. The guilty one confesses and the circle carries you round the oak.",
            "success": "Mud tells no lies. Your ruling stands.",
            "mild_success": "You prove it was a spaniel. They knew that.",
            "mild_failure": "Both spaniels lick you and the evidence is lost.",
            "failure": "You accuse a whippet.",
            "critical_failure": "You are bitten, and then both owners take the dog's side.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Blame a fox",
            "conduct": "shifty",
            "description": "Nobody here owns a fox.",
            "critical_success": "Both owners are so relieved that they share the cost of buying you lunch.",
            "success": "Peace falls over the oak.",
            "mild_success": "They want to believe you, and very nearly do.",
            "mild_failure": "Somebody has a photo, and there's no fox in it.",
            "failure": "They send you to apologise to the bowling club.",
            "critical_failure": "A fox appears, looks deeply hurt and leaves.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Refuse to judge",
            "description": "Nothing good ends a ruling.",
            "critical_success": "Your restraint is so wise that they stop arguing out of shame.",
            "success": "You back away and they carry on without you.",
            "mild_success": "They let you go, a bit disappointed.",
            "mild_failure": "Both sides decide you agree with the other one.",
            "failure": "They stop saving you a spot.",
            "critical_failure": "They decide you dug up the green.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
