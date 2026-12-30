# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_replacement_horse [travel_mishaps/replacement_horse.py]: organise_a_horse_queue on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows travel_replacement_horse, when "organise_a_horse_queue" went badly.

EVENT = {
    "id": "after_travel_replacement_horse_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_replacement_horse",
        "option": "organise_a_horse_queue",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The Official Inquiry",
    "description": "Your horse queue did not go well, and the railway company has opened **an inquiry**. You're summoned to give evidence about what happened at the station.\n\nThere's a diagram of the queue. You're marked with a large red arrow.",
    "options": [
        {
            "label": "Tell it as it was",
            "description": "Every awful detail.",
            "critical_success": "Your account is so honest that the company apologises to you and pays handsomely for your trouble.",
            "success": "They thank you and refund your ticket.",
            "mild_success": "You're cleared, and given a free sandwich.",
            "mild_failure": "Your dates and the horse's don't match.",
            "failure": "You're found partly responsible.",
            "critical_failure": "You're named in the report as a warning to future queue organisers.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+L", "success": "+S"},
        },
        {
            "label": "Blame the horse",
            "description": "It looked at its watch.",
            "critical_success": "The panel agrees entirely, and you're given compensation for your suffering at its hooves.",
            "success": "The blame sticks. The horse isn't there to argue.",
            "mild_success": "They share the blame between you.",
            "mild_failure": "The horse's representative produces witnesses.",
            "failure": "It's pointed out that the horse was the only one who stayed calm.",
            "critical_failure": "The horse arrives in a tie, gives evidence by nodding, and you're fined.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Propose a better system",
            "description": "Numbered tickets. A rota. A second horse.",
            "critical_success": "They adopt it on the spot and pay you as a consultant. Your queue is now studied abroad.",
            "success": "A sensible plan, warmly received.",
            "mild_success": "They take the tickets and drop the second horse.",
            "mild_failure": "Nobody can follow your chart.",
            "failure": "Your new queue collapses during the demonstration.",
            "critical_failure": "They build it, it fails spectacularly, and your name is on every sign.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L"},
        },
    ],
}
