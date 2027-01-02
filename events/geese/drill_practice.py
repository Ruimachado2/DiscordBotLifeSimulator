# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_geese_drill_practice [geese/after_geese_drill_practice.py]: sit_and_watch_politely on a win (in 2 to 8 days)
# --- End of story links ---

# The recreation ground is being used for drill.

EVENT = {
    "id": "geese_drill_practice",
    "title": "Marching on the Playing Field",
    "description": "You'd planned a quiet hour on the playing field. Sixty geese are using it to practise marching: turn left, turn right, all hiss together.\n\nThe one in charge has noticed you standing there with nothing to do.",
    "options": [
        {
            "label": "Join the back rank",
            "description": "Chin up, elbows out.",
            "critical_success": "You're a natural. By the end you're leading all the left turns, and sixty geese follow you without complaining.",
            "success": "You keep up for the whole session and feel marvellous.",
            "mild_success": "You manage the marching, though not the hissing.",
            "mild_failure": "You turn left while everyone else turns right. There's a pile-up.",
            "failure": "You're made to do the group hiss all by yourself until it's right. It's never right.",
            "critical_failure_effects": {"health": -28},
            "critical_failure": "You collapse on the third lap. They march over you, round you and back over you.",
            "checks": {"fitness": 1},
            "sets": {"rep": {"geese": "+2"}},
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
        },
        {
            "label": "Sit and watch politely",
            "description": "It's quite a show.",
            "critical_success": "You applaud at exactly the right moment. They give a second performance in your honour.",
            "success": "It's genuinely impressive, and the goose in charge is pleased you think so.",
            "mild_success": "A nice enough hour, apart from the noise.",
            "mild_failure": "You clap in the middle of the solemn bit.",
            "failure": "You doze off. You wake to sixty geese looking down at you.",
            "critical_failure": "You laugh at a goose who trips. That goose turns out to be the general.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "critical_failure_sets": {"rep": {"geese": "-2"}},
        },
        {
            "label": "Set up your game in the middle anyway",
            "description": "It's a public field.",
            "critical_success": "You, a ball and a lot of courage. The geese stop marching to watch how you play.",
            "success": "They march round you, muttering. You get your hour.",
            "mild_success": "You get half an hour and a few pecked shoelaces.",
            "mild_failure": "They practise a new formation: the one where you're in the middle.",
            "failure": "A group of marching geese takes you off the field, and they are not doing it to honour you.",
            "deadly": "Charged by an entire goose column over a game of draughts",
            "critical_failure": "The drill becomes a charge. You have never run so fast or so far, and it isn't fast or far enough. They march back over you to tidy up the line.",
            "checks": {"fitness": 1, "social": 1},
            "difficulty": "hard",
            "conduct": "selfish",
            "failure_sets": {"rep": {"geese": "-2"}},
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": -20, "stress": 20},
        },
    ],
}
