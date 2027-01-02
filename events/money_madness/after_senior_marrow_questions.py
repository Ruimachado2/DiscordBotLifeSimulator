# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   senior_marrow_questions [money_madness/marrow_years_later.py]: blame_the_geese on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows senior_marrow_questions, when "blame_the_geese" went badly.

EVENT = {
    "id": "after_senior_marrow_questions",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "senior_marrow_questions",
        "option": "blame_the_geese",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "senior",
    ],
    "conditions": {"flags": ["heist_pulled_off"]},
    "title": "Take It Back",
    "description": "You blamed the great marrow theft on the geese, and the geese heard about it. A very serious group of them is at your door with a **very large marrow** and a statement for you to read, saying you were wrong.",
    "options": [
        {
            "label": "Read their statement",
            "key": "read_their_retraction",
            "description": "Every honk of it",
            "critical_success": "You read it with such feeling that they forgive you and leave you the marrow. It wins a prize.",
            "success": "Read, accepted, closed.",
            "mild_success": "Accepted, though you skipped a paragraph.",
            "mild_failure": "They make you start again from the top.",
            "failure": "You mispronounce the king's title.",
            "critical_failure": "Your teeth slip on the word 'innocent' and it sounds like something else entirely.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+XS"},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "mild_success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
                "failure": {"geese": "-1"},
            },
        },
        {
            "label": "Offer them soup",
            "description": "Marrow soup, naturally",
            "critical_success": "It is so good that the royal goose enjoys it and the matter is dropped for ever.",
            "success": "They eat, they calm down, they leave.",
            "mild_success": "They eat it all and still want you to take it back.",
            "mild_failure": "They say it needs salt. A lot.",
            "failure": "They suspect this is the stolen marrow.",
            "critical_failure": "The pan is knocked over and your best rug is never the same.",
            "effects": {"happiness": "+S", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Stand by your story",
            "description": "You're too old to be bullied",
            "critical_success": "You stare them down. They are so impressed by your courage that they accept your version.",
            "success": "They leave, grumbling. You feel twenty again.",
            "mild_success": "They leave, but they leave the marrow in your doorway.",
            "mild_failure": "They settle down on the lawn to wait.",
            "failure": "They write to the parish newsletter again, with drawings.",
            "critical_failure": "Forty geese answer one honk. Your garden does not survive.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+L"},
            "checks": {"health": 1},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-M"},
            "standing": {
                "success": {"geese": "-1"},
                "mild_success": {"geese": "-1"},
                "mild_failure": {"geese": "-1"},
                "failure": {"geese": "-2"},
                "critical_failure": {"geese": "-2"},
            },
        },
    ],
}
