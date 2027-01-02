# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_ail_gutter_ladder [ailments/after_ail_gutter_ladder.py]: go_up_the_ladder on a win (in 2 to 8 days)
#   after_ail_gutter_ladder_badly [ailments/after_ail_gutter_ladder_badly.py]: go_up_the_ladder on a loss (in 2 to 8 days)
# --- End of story links ---

# A blocked gutter and a wobbly ladder

EVENT = {
    "id": "ail_gutter_ladder",
    "title": "The Blocked Gutter",
    "weight": 3,
    "description": "Water is pouring past the window in a solid sheet. Something is in the gutter. The only ladder around has one rung held on with string.",
    "options": [
        {
            "label": "Go up the ladder",
            "description": "It's held this long.",
            "critical_success": "You clear the gutter, find a lost frisbee and climb down like a gymnast.",
            "success": "Up, scoop, down. The water runs where it should.",
            "mild_success": "You clear it and only lose one slipper.",
            "mild_failure": "The ladder lurches and you bang your elbow getting off.",
            "failure": "The string gives way and you come down on the patio.",
            "deadly": "Went up the ladder one rung further than the ladder had",
            "critical_failure": "You go up past the top rung in search of the gutter and fall the whole way. The ambulance crew know the ladder by name. They won't need to come for you again.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -30, "stress": 15},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fair_strongman_pupil",
                                "option": "get_him_to_train_you_instead",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "With your strongman shoulders you barely need the rungs. Up, scoop, down, and a little flex for the window.",
                    "failure": "You go up with all the confidence a strongman gave you. The string on that rung had not been trained at all.",
                }
            ],
        },
        {
            "label": "Poke it with a broom from the window",
            "description": "Lean out. Only a bit.",
            "critical_success": "One jab and the whole clog flies out in a single satisfying lump.",
            "success": "A few prods and it's clear.",
            "mild_success": "It clears, mostly down your sleeve.",
            "mild_failure": "You wrench your shoulder reaching for it.",
            "failure": "You lean too far and land in the flower bed.",
            "critical_failure": "You and the broom leave the window together.",
            "checks": {"health": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-L"},
        },
        {
            "label": "Leave it and put out buckets",
            "description": "It can't rain for ever.",
            "critical_success": "The rain stops at once and a bird takes the clog home for a nest.",
            "success": "The buckets cope and the rain gives up.",
            "mild_success": "You empty buckets all day, but stay on the ground.",
            "mild_failure": "The buckets overflow and you're up half the night.",
            "failure": "The damp gets into the walls and then into your chest.",
            "critical_failure": "The ceiling comes down on you in the night, gutter water and all.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+XS"},
            "failure_effects": {"health": "-M", "stress": "+L"},
        },
    ],
}
