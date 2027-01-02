# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mutation_gills_swimming_gala [mutations/gills_swimming_gala.py]: run_a_breathe_like_a_fish_class_instead on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows mutation_gills_swimming_gala, when "run_a_breathe_like_a_fish_class_instead" went badly.

EVENT = {
    "id": "after_mutation_gills_swimming_gala",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "mutation_gills_swimming_gala",
        "option": "run_a_breathe_like_a_fish_class_instead",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["mut_gills"]},
    "title": "A Certificate in Fish",
    "description": "Your 'breathe like a fish' class ended badly. The leisure centre says you may try again, but only with a **proper qualification**. There's an exam, set by a very old man and a haddock poster.",
    "options": [
        {
            "label": "Revise properly",
            "description": "Gills are not enough",
            "critical_success": "Top marks. The centre hands you a certificate, a regular slot and a signing-on fee.",
            "success": "A solid pass. You know your fins at last.",
            "mild_success": "You only just pass, and they write it in pencil.",
            "mild_failure": "You know how to breathe, but not why.",
            "failure": "You revise the wrong fish all week.",
            "critical_failure": "You answer every question 'glub' and are asked to leave.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "mild_success": "+XS"},
        },
        {
            "label": "Take the practical instead",
            "description": "Show them, don't tell them",
            "critical_success": "You stay under so long that the examiner does his crossword twice, then gives you a distinction.",
            "success": "A fine display. He's satisfied.",
            "mild_success": "You pass, but lose a sock down the drain.",
            "mild_failure": "He wanted to see you on dry land.",
            "failure": "Your gills are too nervous to work in front of people.",
            "critical_failure": "You surface under his clipboard and take him in with you, watch and all.",
            "effects": {"fitness": "+M", "health": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Give up teaching",
            "description": "Keep your gills to yourself",
            "critical_success": "You take up quiet solo swims at dawn. Your gills and your nerves have never been happier.",
            "success": "A weight off. The water is just for fun again.",
            "mild_success": "You're relieved, though you liked the lanyard.",
            "mild_failure": "A former pupil follows you to the baths.",
            "failure": "Former pupils want their money back again, out of habit.",
            "critical_failure": "The man with no gills starts his own class, using your name.",
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
    ],
}
