# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   diy_bird_tenants [diy/bird_tenants.py]: follow_the_plan on a win (in 6 to 14 days)
# --- End of story links ---

# The Bird Box

EVENT = {
    "id": "diy_birdhouse",
    "stages": ["teen", "young_adult"],
    "title": "The Bird Box",
    "description": "You've got some spare bits of wood, a saw and a plan for a bird box. The plan is mostly a drawing of a very happy bird.",
    "options": [
        {
            "label": "Follow the plan",
            "description": "Trust the happy bird.",
            "critical_success": "A robin moves in within the hour and brings its friends to admire. A garden centre orders a dozen.",
            "success": "It's a proper bird box with a proper roof.",
            "mild_success": "It's a bird box. The hole is square.",
            "mild_failure": "You saw through the plan.",
            "failure": "It falls apart when a sparrow looks at it.",
            "critical_failure": "You've built a box with no hole, and nailed your own sleeve inside.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Build a bird mansion",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_bird_tenants",
                                "option": "fix_the_roof",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your old tenants heard about the roof work. Their relations are already queueing.",
                    "failure": "Your old tenants supervise, loudly, and you get a splinter the size of a pencil.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_birdhouse",
                                "option": "follow_the_plan",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Word from the old bird box is good. Several birds are queueing for the upgrade.",
                },
            ],
            "description": "Turrets.",
            "critical_success": "It has a balcony. A goose inspects it, approves and tells the others you can be trusted.",
            "success": "It's very bright and fancy, and several birds are queueing.",
            "mild_success": "One turret, leaning.",
            "mild_failure": "It's too heavy for the branch.",
            "failure": "You get a splinter the size of a pencil.",
            "critical_failure": "A magpie takes the mansion and then your watch.",
            "checks": {"happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": "-XS", "stress": 15},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"geese": "+1"}},
            "sets": {"flags": ["mood_inspired"]},
        },
        {
            "label": "Leave out a cardboard box",
            "description": "Birds aren't fussy.",
            "critical_success": "The birds adore it. Birds clearly have strange taste.",
            "success": "A wren has a look and stays.",
            "mild_success": "A snail moves in.",
            "mild_failure": "It rains.",
            "failure": "A cat moves in.",
            "critical_failure": "A very large pigeon moves in and demands room service.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
