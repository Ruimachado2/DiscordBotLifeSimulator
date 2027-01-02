# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_allot_compost [allotments/after_allot_compost.py]: write_to_the_marrow on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_allot_compost, when "write_to_the_marrow" went badly.

EVENT = {
    "id": "then_allot_compost",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_allot_compost",
        "option": "write_to_the_marrow",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "adult",
        "senior",
    ],
    "title": "The Marrow Question",
    "description": "Your **letter to the marrow** did nothing to stop it growing. It's now as long as a canoe, and its owner is asking what you are going to do about it.",
    "options": [
        {
            "label": "Make it into soup",
            "description": "One marrow, one very large pot.",
            "critical_success": "The soup feeds half the town, who declare it the best in years. The marrow saga ends in glory.",
            "success": "A week of soup for everyone, and no more marrow.",
            "mild_success": "It's soup, but it's watery soup, and plenty of it.",
            "mild_failure": "The marrow won't fit through the door.",
            "failure": "The pot boils over and takes the hob with it.",
            "critical_failure": "You cut it open and find a smaller, angrier marrow. It takes your knife, breaks your pan and bites you.",
            "effects": {"social": "+M", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": -40},
        },
        {
            "label": "Write a very sorry letter",
            "key": "write_a_grovelling_apology",
            "description": "Maybe you sounded rude.",
            "critical_success": "The marrow stops that very night. It wins a rosette and you are forgiven for ever.",
            "success": "It stops growing. You both move on.",
            "mild_success": "It slows to a crawl, which will do.",
            "mild_failure": "It grows round the apology and keeps it.",
            "failure": "It swells so much the shed door won't open.",
            "critical_failure": "It rolls onto your foot and stays there till the show.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Launch it on the duck pond",
            "description": "Hollow it out and set sail.",
            "critical_success": "It's a magnificent boat. You're rowed round to cheers and the marrow has found its calling.",
            "success": "It floats. Children queue for rides.",
            "mild_success": "It floats, mostly on its side.",
            "mild_failure": "The ducks claim it at once.",
            "failure": "It sinks with you aboard.",
            "critical_failure": "It drifts into the frogs' best lily patch.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
            "standing": {"critical_failure": {"frogs": "-1"}},
        },
    ],
}
