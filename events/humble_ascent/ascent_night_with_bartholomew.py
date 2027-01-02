# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ascent_the_modest_trial [humble_ascent/ascent_the_modest_trial.py]: any option (in 1 to 2 days)
# Always books:
#   ascent_sister_ottoline [humble_ascent/ascent_sister_ottoline.py]: any option (in 1 to 2 days), if its conditions hold
# --- End of story links ---

# The Humble Ascent, part three: how you treat him matters later.

EVENT = {
    "id": "ascent_night_with_bartholomew",
    "title": "A Night With Bartholomew",
    "description": "Every candidate minds Bartholomew from dusk until dawn. You get a stool, a blanket, a flask and no instructions.\n\nThe hall door clicks shut. Bartholomew looks at you for a very long time, then at the blanket.",
    "faction": "cult",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [{"event": "ascent_the_modest_trial", "in_days": [1, 2]}],
    "conditions": {"form": "human", "flags": ["llama_follower"]},
    "options": [
        {
            "label": "Give him the blanket",
            "description": "You've a coat. He's only got fleece.",
            "conduct": "kind",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "sets": {"flags": ["ascent_friend"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["ascent_showy"]},
                    "success": "He accepts it, and doesn't seem to hold the afternoon's performance against you. By dawn he's asleep on your foot.",
                }
            ],
            "critical_success": "He takes half and drapes the other half over you, with his teeth. You wake at dawn, friends for life.",
            "success": "He accepts it very seriously. By dawn he's asleep with his chin on your knee.",
            "mild_success": "He wears it badly and likes you for it. You're a little cold, and a friend.",
            "mild_failure": "He eats a corner and hands you the soggy end. It's a long, chilly night.",
            "failure": "He takes the blanket, the stool and most of the floor. You catch a chill and no thanks.",
            "critical_failure": "He gets tangled, panics and blames you. You spend the night in the porch, sneezing.",
        },
        {
            "label": "Stay up and hum to him",
            "description": "All night, on one note.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["ascent_friend"]},
            "failure_sets": {"flags": ["ascent_grudge"]},
            "critical_success": "Somewhere past three he hums back. Nobody has ever had a duet out of him.",
            "success": "You hum until the birds start. He looks at you as if you'll do.",
            "mild_success": "Your note wanders, but you keep at it. He forgives you by breakfast.",
            "mild_failure": "You nod off mid-hum and wake him with a snort. He remembers it.",
            "failure": "You're flat, and he's particular. He turns his back until dawn.",
            "critical_failure": "You hit a high note. He spits, and goes on spitting again and again.",
        },
        {
            "label": "Tie him up and get some sleep",
            "description": "He can wait. You've had a long week.",
            "conduct": "selfish",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "choice_sets": {"flags": ["ascent_grudge"]},
            "critical_success": "You sleep very deeply and he doesn't move an inch. He just watches. He won't forget this.",
            "success": "A fine night's rest. In the morning he won't look at you.",
            "mild_success": "You sleep in snatches, with the feeling of being stared at.",
            "mild_failure": "Your knot is poor. You find him at dawn in the food cupboard, looking at you crossly.",
            "failure": "He hums all night, at your ear, out of spite.",
            "critical_failure": "He unties himself, ties your laces together and goes out for the night.",
        },
        {
            "label": "Ask him what he thinks of all this",
            "description": "Nobody else ever does.",
            "checks": {"happiness": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["ascent_friend"]},
            "failure_sets": {"flags": ["ascent_grudge"]},
            "critical_success": "He gives it serious thought until dawn, then rests his forehead on yours. You've been told something.",
            "success": "You talk, he listens. It's the best conversation you've had in weeks.",
            "mild_success": "He seems to have no strong views, and is glad to be asked.",
            "mild_failure": "You talk so much that he can't get a hum in. He's annoyed.",
            "failure": "He takes the question badly. Perhaps he's been asked before, and nobody waited.",
            "critical_failure": "You answer it for him. He walks to the far corner and stays there.",
        },
    ],
}
