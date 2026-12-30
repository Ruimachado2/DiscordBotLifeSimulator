# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   goose_lodger_bathroom [goose_lodger/bathroom.py]: bang_on_the_door on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows goose_lodger_bathroom, when "bang_on_the_door" went badly.

EVENT = {
    "id": "after_goose_lodger_bathroom",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["goose_lodger"],
    },
    "after": {
        "event": "goose_lodger_bathroom",
        "option": "bang_on_the_door",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Bathroom Rota",
    "description": "Banging on the bathroom door did you no good at all. A few days later a **rota** appears on it, written in soap. The goose has given itself every slot but one: Thursday, quarter past five, in the morning.",
    "options": [
        {
            "label": "Rewrite the rota",
            "description": "Fair shares, in permanent pen",
            "critical_success": "Your rota is so clear and fair that even a goose can't argue. Hot water is yours again.",
            "success": "A grudging honk. You get your evenings back.",
            "mild_success": "You win mornings. It wins weekends.",
            "mild_failure": "It eats the pen.",
            "failure": "It adds a new slot for itself called 'all the other times'.",
            "critical_failure": "It takes the soap, the plug and the towel rail and holds them to ransom.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Take the dawn slot",
            "description": "A bath is a bath",
            "critical_success": "The dawn bath is glorious. Birdsong, steam and nobody honking. You feel brand new.",
            "success": "Early, but lovely and hot.",
            "mild_success": "Lukewarm, but yours.",
            "mild_failure": "You sleep in the tub and wake up cold.",
            "failure": "The goose used all the hot water at five.",
            "critical_failure": "The goose has changed the rota overnight. You meet in the doorway and only one of you wins.",
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Wash at the swimming baths",
            "description": "Let it have the bathroom",
            "critical_success": "You swim, you steam and you come home gleaming. Why didn't you do this before?",
            "success": "A proper hot shower, no feathers.",
            "mild_success": "The shower is good when it works.",
            "mild_failure": "You forget your towel and dry off with a sock.",
            "failure": "The baths are shut. You walk home unwashed and itchy.",
            "critical_failure": "You come home clean to find it's had friends round in the bath.",
            "effects": {"fitness": "+S", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
        },
    ],
}
