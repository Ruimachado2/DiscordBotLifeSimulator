# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   depression_spider_plant_babies [depression/depression_spider_plant_babies.py]: any option except let_it_be on a win (in 8 to 25 days)
# --- End of story links ---

# The Droopy Houseplant

EVENT = {
    "id": "depression_houseplant",
    "conditions": {"flags": ["depressed"]},
    "weight": 2,
    "title": "The Droopy Houseplant",
    "description": (
        "The spider plant on the windowsill has seen better days. Its "
        "leaves are flopped over the edge of the pot like it's had a "
        "long week too. It was a housewarming present, and you used to "
        "talk to it.\n\n"
        "It's still a bit green in the middle."
    ),
    "options": [
        {
            "label": "Give it a drink",
            "description": "One glass of water. That's all it asks.",
            "critical_success": "By the evening it has perked right up, and you notice a tiny new shoot. You water yourself too: a glass of water, then a proper meal.",
            "success": "A glass of water, and within an hour it's sitting up straighter. So, oddly, are you.",
            "mild_success": "It drinks the lot. It's not quite better yet, but neither of you is giving up.",
            "mild_failure": "You fill the glass, then sit down for a minute, and the minute becomes the afternoon. It'll get a drink tomorrow.",
            "failure": "You water it, but it looks the same. It's hard not to take that personally.",
            "critical_failure": "You give it a big drink and the bottom of the pot falls out. There's soil all over the carpet, and the plant looks at you reproachfully.",
            "difficulty": "easy",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "sets": {"gloom": "-2"},
            "failure_effects": {"happiness": "-XS"},
        },
        {
            "label": "Repot it, properly",
            "description": "New soil, a bigger pot, the whole job.",
            "critical_success": "Hands in the soil, radio on, sun on your back. You repot the spider plant, then the babies it's been growing, and end the day with five plants and a little jungle.",
            "success": "It's messy, slow, and the most absorbed you've felt in weeks. The plant looks delighted in its new home.",
            "mild_success": "You get it into a bigger pot, more or less. The kitchen looks like a badger lives there, but you did it.",
            "mild_failure": "You get the old pot off and run out of energy. The plant spends the night in a mixing bowl.",
            "failure": "Halfway through you can't remember why it mattered. You leave it, and feel bad about the half-done job.",
            "critical_failure": "You find a spider in the spider plant. A real one, enormous. You both scream, and only one of you recovers.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "sets": {"gloom": "-3"},
            "failure_effects": {"happiness": "-XS"},
        },
        {
            "label": "Take a cutting to a friend",
            "description": "It has babies. Somebody should have one.",
            "critical_success": "Your friend is thrilled, puts the kettle on and shows you every plant they own. You stay for tea, then dinner, then a long talk you didn't know you needed.",
            "success": "You hand over a little cutting in a jam jar. They're touched you thought of them, and you have a proper chat on the doorstep.",
            "mild_success": "They're out, so you leave it on the step with a note. Later they send a photo of it on their windowsill, and a heart.",
            "mild_failure": "You get to their door with the jam jar and can't quite bring yourself to knock. You'll try another day.",
            "failure": "They're polite about it, but you can tell they're busy. You walk home feeling like you've intruded.",
            "critical_failure": "You trip on their step and the jam jar goes flying. The cutting lands in their cat's water bowl. The cat seems pleased.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"gloom": "-3"},
            "failure_effects": {"happiness": "-XS"},
        },
        {
            "label": "Let it be",
            "description": "It's a plant. It'll manage. Probably.",
            "critical_success": "It turns out spider plants are tougher than anyone thinks. A week later it's flourishing on its own, and that's somehow very reassuring.",
            "success": "You leave it to it. It doesn't seem to mind, and you don't have to do anything today.",
            "mild_success": "It's still droopy, but it's still there. You know the feeling.",
            "mild_failure": "Every time you walk past it, it seems droopier. It's starting to feel like a metaphor.",
            "failure": "By the end of the week it's gone crispy, and you feel worse about it than makes sense.",
            "critical_failure": "Your mum visits, sees the plant, and says 'Oh, love.' Just that. It's somehow the worst thing anyone has ever said.",
            "difficulty": "easy",
            "checks": {"stress": -1},
            "effects": {"stress": "-XS"},
        },
    ],
}
