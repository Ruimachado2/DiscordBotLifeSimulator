# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   gnome_old_habits [gnome/old_habits.py]: any option except cling_on on a win (in 4 to 12 days), if its conditions hold
# --- End of story links ---

# A way out: being dropped.

EVENT = {
    "id": "gnome_butterfingers",
    "title": "Whoops",
    "forms": ["gnome"],
    "weight": 1,
    "weight_grows": 4,
    "description": "Somebody is moving you to get at the hosepipe. Their hands are wet. They've got a phone wedged under their chin and they're saying, 'No, Janet, listen.'\n\nYou can feel yourself start to slip. Across the lawn, the hedgehog with the lantern has the look of somebody who knows a way out when they see one.",
    "options": [
        {
            "label": "Let yourself fall",
            "description": "Take a deep breath, or think about one.",
            "critical_success": "You burst like an egg, and stand up human and good as new. Janet hears the whole thing and tells everybody.",
            "success": "Crash! And there you are, sitting on the patio in a heap of concrete, human and laughing.",
            "mild_success": "You split down the middle, and out you climb, dusty and human. 'I'll call you back, Janet,' they say.",
            "mild_failure": "You crack, but only down the back. They glue you.",
            "failure": "You land in the soft flowerbed. You've never been so annoyed to be safe.",
            "critical_failure": "You miss the hosepipe and hit the path. There are bits of gnome as far as the water barrel, and nobody can find the nose.",
            "deadly": "Smashed to bits on the garden path",
            "checks": {"health": 1},
            "effects": {"happiness": "+XL"},
            "failure_effects": {"health": -20},
            "difficulty": "hard",
            "sets": {"form": "human"},
        },
        {
            "label": "Slip at just the right angle",
            "description": "Step, wall, patio. You've had time to plan this.",
            "critical_success": "It's so perfect that it makes a noise like a bell. You're human, and the hedgehog has dropped its lantern.",
            "success": "Step. Wall. Patio. You step out of the pieces, human, and take a small bow.",
            "mild_success": "Step, wall, drainpipe, patio. It isn't how you drew it, but you're human.",
            "mild_failure": "You do step and wall perfectly, and then somebody catches you. They're so proud of themselves.",
            "failure": "You miss the wall and stick in the lawn, head first, for three days.",
            "critical_failure": "Step, wall, pond.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "sets": {"form": "human"},
        },
        {
            "label": "Cling on",
            "description": "You've grown fond of the hat.",
            "critical_success": "They hang up, sit down next to you and have a good long think. You like to feel that you helped.",
            "success": "Safe. The other ornaments look quietly impressed by your grip.",
            "mild_success": "They get a better grip. You're back on the lawn in time for the evening.",
            "mild_failure": "They drop you on the grass and don't pick you up until Friday.",
            "failure": "They put you on top of the shed, 'out of the way'. There's a wind up there.",
            "critical_failure": "You take a sleeve with you, and most of a jumper, and get blamed for both.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-M", "fitness": "+S"},
            "failure_effects": {"stress": 15},
            "difficulty": "easy",
        },
    ],
}
