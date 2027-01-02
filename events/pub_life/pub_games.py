# Shove Ha'penny

EVENT = {
    "id": "pub_shove_halfpenny",
    "stages": ["senior"],
    "title": "Shove Ha'penny",
    "description": "The regulars need a fourth player for shove ha'penny, a game of sliding coins up a board. The last fourth player left after an incident nobody will talk about. There's a pot of money on the table.",
    "options": [
        {
            "label": "Play",
            "description": "Roll up your sleeves.",
            "critical_success": "You've the wrist of a champion and the pot comes home with you.",
            "success": "A respectable win.",
            "mild_success": "You hold your own.",
            "mild_failure": "Your coin goes in somebody's pint.",
            "failure": "You lose the money you put in.",
            "critical_failure": "Your coin takes out a pair of spectacles.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S", "money": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Keep score",
            "description": "Chalk in hand.",
            "critical_success": "Your scoring is so fair that they make it a permanent post, with a pension of pork scratchings.",
            "success": "You keep it all straight.",
            "mild_success": "You keep it mostly straight.",
            "mild_failure": "You smudge a round.",
            "failure": "Both sides blame you.",
            "critical_failure": "You chalk on the landlord's prize photograph.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"social": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["quirk_what_if"]},
                    "success": "You check every mark twice. You keep it all straight.",
                }
            ],
        },
        {
            "label": "Ask about the incident",
            "description": "Lower your voice.",
            "critical_success": "They tell you everything, and it's the finest story you've ever heard.",
            "success": "You get most of it.",
            "mild_success": "You get a hint involving a trifle.",
            "mild_failure": "They change the subject.",
            "failure": "The table goes silent.",
            "critical_failure": "You're now the second incident.",
            "checks": {"social": 1},
            "effects": {"intelligence": "+S", "happiness": "+XS"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
