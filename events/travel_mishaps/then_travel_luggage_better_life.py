# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_travel_luggage_better_life [travel_mishaps/after_travel_luggage_better_life.py]: promise_it_more_holidays on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_travel_luggage_better_life, when "promise_it_more_holidays" went badly.

EVENT = {
    "id": "then_travel_luggage_better_life",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_travel_luggage_better_life",
        "option": "promise_it_more_holidays",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Suitcase on Strike",
    "description": "**Your talk of holidays with your suitcase went badly.** This morning it's standing in the hall with a protest sign taped to its handle, and it won't carry so much as a sock.",
    "options": [
        {
            "label": "Book a day trip",
            "description": "A promise it can see",
            "critical_success": "One sunny day by the sea and it's yours for life. It even finds some money hidden inside itself for the ice creams.",
            "success": "The protest sign comes down on the train home.",
            "mild_success": "It enjoys it, but calls it 'not abroad'.",
            "mild_failure": "The train is replaced by a bus.",
            "failure": "It rains all day and it blames you.",
            "critical_failure": "It gets left on the platform, and the fee for getting it back is yours.",
            "effects": {"happiness": "+M", "social": "+XS"},
            "failure_effects": {"money": "-M", "stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Negotiate with it",
            "description": "Point by point",
            "critical_success": "You reach a deal so fair that it shakes your hand with a strap and packs for you ever after.",
            "success": "Terms agreed: a wipe down and no overpacking.",
            "mild_success": "It drops the sign but keeps a badge.",
            "mild_failure": "It wants wheels oiled first, by a professional.",
            "failure": "You concede far too much.",
            "critical_failure": "Your holdall joins the strike.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Use a carrier bag",
            "description": "Two can play",
            "critical_success": "The suitcase is so upset to be replaced that it apologises, polishes itself and begs to be of use.",
            "success": "You manage fine. It notices.",
            "mild_success": "The bag works, and then it doesn't.",
            "mild_failure": "The handle stretches all the way to the floor.",
            "failure": "The bag splits outside the shops.",
            "critical_failure": "The suitcase posts a photo of you with the bag, and everyone shares it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+M"},
            "checks": {"social": 1},
        },
    ],
}
