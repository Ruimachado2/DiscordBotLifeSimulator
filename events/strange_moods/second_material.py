# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   strange_mood_fey [strange_moods/fey_mood.py]: any option (next day)
# Always books:
#   strange_mood_creation [strange_moods/creation.py]: any option (next day)
# --- End of story links ---

# The strange mood demands a second material, something that once grew.

EVENT = {
    "id": "strange_mood_second_material",
    "title": "The Mood Demands More",
    "description": "The character hasn't slept. The shed is full of drawings nobody can understand. They grab you by the sleeve and say, very seriously: 'Something that GREW. I need something that grew.'\n\nGet it right, and the mood will be pleased. Get it wrong, and it will notice.",
    "followup_only": True,
    "options": [
        {
            "label": "Steal the neighbour's prize marrow",
            "conduct": "shifty",
            "description": "It's very big. It definitely grew.",
            "critical_success": "The marrow is enormous, glossy and perfect. The mood is delighted. The neighbour will never know. They will definitely know.",
            "success": "The marrow is acquired. The character carries it home like a baby.",
            "mild_success": "The marrow is a bit soft, but it grew, and that's what counts.",
            "mild_failure": "It turns out to be a plastic marrow for the show display. The mood is not fooled.",
            "failure": "The neighbour catches them and chases them with a hoe. They come home with a single courgette.",
            "critical_failure": "They take the wrong vegetable. It's a pumpkin. It's the neighbour's child's pumpkin.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "standing": {"critical_failure": {"neighbours": "-2"}, "failure": {"neighbours": "-1"}},
            "sets": {"flags": ["fey_inspired"]},
            "failure_sets": {"flags": ["fey_wrong_material"]},
        },
        {
            "label": "Saw a bit off the park bench",
            "description": "Oak. Lovely old oak.",
            "critical_success": "A perfect plank of ancient oak, smelling of a hundred summers. The mood purrs.",
            "success": "A good bit of oak. The bench wobbles slightly now. Nobody notices.",
            "mild_success": "A splintery piece of oak. It grew, a long time ago.",
            "mild_failure": "It's not oak, it's painted plastic. The mood sulks.",
            "failure": "The park keeper takes the saw away. They come home with a twig.",
            "critical_failure": "The whole bench collapses with a pensioner on it. They come home with guilt instead of oak.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["fey_inspired"]},
            "failure_sets": {"flags": ["fey_wrong_material"]},
        },
        {
            "label": "Give them the office plant",
            "conditions": {"flags": ["has_job"]},
            "description": "It's been growing for years, unloved.",
            "critical_success": "The office plant turns out to be a rare, ancient specimen. The mood is overjoyed. It may even be a little bit in love.",
            "success": "The plant goes into the shed. The character thanks it, personally.",
            "mild_success": "The plant is half dead, but it did grow, once. The mood accepts it.",
            "mild_failure": "It's a fake plant. Nobody watered it for years because it was fake. The mood is disgusted.",
            "failure": "The plant belongs to the boss, who wants it back. Right now.",
            "critical_failure": "The plant bites. Nobody knew it was that kind of plant.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["fey_inspired"]},
            "failure_sets": {"flags": ["fey_wrong_material"]},
        },
        {
            "label": "Give them a bag of Lego instead",
            "description": "It's very colourful. Maybe they won't notice.",
            "critical_success": "Against all odds, the mood decides Lego is fine. It grew... in a factory. The character is somehow inspired.",
            "success": "The mood squints at the Lego. It's not right, but it's not wrong enough to complain.",
            "mild_success": "The mood accepts the Lego with a deep, disappointed sigh.",
            "mild_failure": "The mood notices. Immediately. The character stares at you for an hour.",
            "failure": "The mood is offended. The character steps on a piece of Lego, which doesn't help.",
            "critical_failure": "The mood is furious. The character builds a small Lego model of you and glares at it.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "difficulty": "hard",
            "sets": {"flags": ["fey_inspired"]},
            "failure_sets": {"flags": ["fey_wrong_material"]},
        },
        {
            "label": "Give them the run of the kitchen",
            "description": "A baker in a mood wants one material: all of the butter.",
            "critical_failure": "They ice the cat, then the walls, and have gone quite mad.",
            "failure": "It collapses, and something in them collapses with it.",
            "mild_failure": "It sinks. They sit beside it for a long time.",
            "mild_success": "A very good, slightly lopsided nine-tier cake.",
            "success": "The Cake That Never Goes Stale. People weep at it.",
            "critical_success": "A masterpiece in sponge. Pilgrims arrive with their own forks.",
            "conditions": {
                "experiences": ["master_baker"],
            },
            "checks": {
                "happiness": 1,
            },
            "sets": {
                "flags": [
                    "item_artefact_cake",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ],
            },
            "failure_sets": {
                "flags": [
                    "gone_mad",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ],
            },
            "effects": {
                "stress": "-L",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+L",
            },
        },
    ],
    "followup": {"event": "strange_mood_creation", "in_days": 1},
}
