# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   play_mints_run_out [amateur_dramatics/mints_run_out.py]: leave_mints_and_go on a win (in 4 to 12 days)
# --- End of story links ---

# Something in the Lighting Box

EVENT = {
    "id": "play_stage_ghost",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Something in the Lighting Box",
    "description": "The spotlight keeps following you. There is nobody in the lighting box. There is a half-eaten packet of mints.",
    "options": [
        {
            "label": "Give it your best side",
            "description": "An audience is an audience.",
            "critical_success": "You deliver a monologue to nobody, and the empty box applauds. You've never felt so seen.",
            "success": "The light follows you loyally through the whole rehearsal. Lovely.",
            "mild_success": "The light follows you, then drifts to Gerry.",
            "mild_failure": "It follows you to the toilet.",
            "failure": "The light turns green and everyone says you look ill.",
            "critical_failure": "It follows you home and shines through the curtains all night.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "sets": {
                "flags": [
                    "mood_inspired",
                ],
            },
        },
        {
            "label": "Go up and look",
            "description": "Up the ladder.",
            "critical_success": "You find nobody, a perfectly trimmed lamp and a tin of back wages from 1973 addressed to 'Whoever Climbs'.",
            "success": "Nobody there. You take a mint and it seems to be all right with that.",
            "mild_success": "Nobody there, but you bang your head in a thorough way.",
            "mild_failure": "The ladder is taken away.",
            "failure": "Someone, somewhere very close, asks you to mind the mints.",
            "critical_failure": "You miss a rung and arrive on stage from above, unscripted, through the trapdoor and into the cellar full of spare thrones. It gets the only standing ovation of the run.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "health": -15,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_night_watch",
                                "option": "sit_up_all_night",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Nobody there. You've sat up with an otter; you take a mint and wait it out quite calmly.",
                }
            ],
            "deadly": "Made an entrance from the lighting rig",
        },
        {
            "label": "Leave mints and go",
            "description": "Keep it sweet.",
            "critical_success": "Next night the lighting is the best the society has ever had, and there's a mint in your coat.",
            "success": "The spotlight dips politely.",
            "mild_success": "It takes the mints and keeps following.",
            "mild_failure": "Wrong sort of mints. The lights flicker crossly.",
            "failure": "It plunges you into darkness mid-scene.",
            "critical_failure": "Every bulb in the hut blows, and the fuse box spits sparks at you.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": 15,
            },
            "critical_failure_sets": {
                "flags": [
                    "mood_electrified",
                ],
            },
        },
    ],
}
