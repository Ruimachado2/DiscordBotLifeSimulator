# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_travel_replacement_horse [travel_mishaps/after_travel_replacement_horse.py]: hand_it_to_the_man_in_the_suit on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_travel_replacement_horse, when "hand_it_to_the_man_in_the_suit" went badly.

EVENT = {
    "id": "then_travel_replacement_horse",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_travel_replacement_horse",
        "option": "hand_it_to_the_man_in_the_suit",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Bring Back the Queue",
    "description": "**Handing the horse queue to the man in the suit went badly.** A group of commuters has tracked you down, with a petition written on the backs of their tickets. The horse has signed with a hoof.",
    "options": [
        {
            "label": "Take charge again",
            "key": "take_back_the_reins",
            "description": "One last shift",
            "critical_success": "Order is back by nine. The commuters collect so much money for you that you're quite embarrassed.",
            "success": "The queue forms, the horse nods, all is well.",
            "mild_success": "You restore order to the front half.",
            "mild_failure": "The man in the suit disputes your authority.",
            "failure": "The horse has got used to the chaos.",
            "critical_failure": "There are now two queues, and both are cross with you.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Train up a successor",
            "description": "Find somebody sensible",
            "critical_success": "You find a retired dinner lady who runs it like clockwork, and the station sends you flapjacks for life.",
            "success": "A nice student takes over and does well.",
            "mild_success": "They're keen, if a bit loud.",
            "mild_failure": "Your successor wants a suit too.",
            "failure": "Your successor is frightened of horses.",
            "critical_failure": "You appoint the man's brother by mistake.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Sign it yourself and go",
            "description": "Solidarity from a distance",
            "critical_success": "They're so moved to have your name that they sort it out themselves and save you a place for ever.",
            "success": "They thank you and storm off to the station.",
            "mild_success": "They take the signature but look hurt.",
            "mild_failure": "They ask for your address too.",
            "failure": "The petition is against you, on the other side.",
            "critical_failure": "The horse waits outside your door until you feel you must go.",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S", "stress": 20},
        },
    ],
}
