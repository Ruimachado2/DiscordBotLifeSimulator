# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_pufferfish_class [dating_disasters/pufferfish_class.py]: make_a_sandwich_instead on a win (in 2 to 8 days)
# --- End of story links ---

# Follows date_pufferfish_class, when "make_a_sandwich_instead" went well.

EVENT = {
    "id": "after_date_pufferfish_class",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "date_pufferfish_class",
        "option": "make_a_sandwich_instead",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"partner": "single"},
    "title": "The Chef Wants a Word",
    "description": "You answered a **deadly pufferfish with a sandwich**, and the tiny chef in the tall hat has not forgotten. A card arrives in his tiny handwriting. His restaurant inspector comes on Friday, and he wishes to serve her something that will not kill her.",
    "options": [
        {
            "label": "Teach him the sandwich",
            "description": "Start with bread. Real bread.",
            "critical_success": "The inspector gives him a star for it. He names it after you and pays you for the recipe.",
            "success": "He follows your instructions solemnly, and the inspector asks for seconds.",
            "mild_success": "He insists on a very tall sandwich, but the filling is yours and it goes down well.",
            "mild_failure": "He adds pufferfish 'for interest'. You remove it, twice.",
            "failure": "He argues about butter until the inspector gets bored and leaves.",
            "critical_failure": "He cuts the sandwich 'the professional way' and it flies into the inspector's lap.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Cook it for him yourself",
            "description": "Wear a modest hat.",
            "critical_success": "The inspector declares it the finest lunch in the county. The chef nearly smiles.",
            "success": "A clean plate, a happy inspector and a chef who shakes your hand.",
            "mild_success": "It's a decent sandwich. She writes 'fine' and he is thrilled.",
            "mild_failure": "You run out of cheese and improvise with what's in the fridge, which is fish.",
            "failure": "The bread is stale and the chef takes the blame very loudly, at you.",
            "critical_failure": "You set the toaster, the tea towel and your hat alight.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Politely refuse",
            "description": "You have your own lunch to make.",
            "critical_success": "He is so moved by your honesty that he cancels the inspection and takes a holiday.",
            "success": "He accepts this with dignity and sends you a jar of pickle.",
            "mild_success": "He agrees, not very happily, and hangs up his hat for a minute.",
            "mild_failure": "He replies with a picture of his sad face.",
            "failure": "He posts you a raw fish, which is a threat, probably.",
            "critical_failure": "He turns up at your door at dawn with the hat and will not leave until lunch.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
    ],
}
