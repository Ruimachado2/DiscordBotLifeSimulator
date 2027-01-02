# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_freak_garage_door_descent [freak_accidents/after_freak_garage_door_descent.py]: shout_for_the_whole_street on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_freak_garage_door_descent, when "shout_for_the_whole_street" went badly.

EVENT = {
    "id": "then_freak_garage_door_descent",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_freak_garage_door_descent",
        "option": "shout_for_the_whole_street",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Noise Notice",
    "description": "Your **shouting at the whole street's stuck things** went badly. Now a man from the council is on your step holding a form headed UNLICENSED USE OF A VOICE.",
    "options": [
        {
            "label": "Fill in the form",
            "description": "Do it properly.",
            "critical_success": "Your answers are so neat that he grants you a licence, and it turns out licensed shouters get paid.",
            "success": "All in order. The form is stamped and filed.",
            "mild_success": "Accepted, with a warning about your volume on Sundays.",
            "mild_failure": "Box nine asks for your loudest word. You can't choose.",
            "failure": "You've used the wrong colour ink and must start again.",
            "critical_failure": "You read the last box aloud, too loudly, and are fined on the spot.",
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Plead in a whisper",
            "description": "Show how quiet you can be.",
            "critical_success": "He is so charmed that he tears up the form and accepts a cup of tea.",
            "success": "He lets you off with a nod.",
            "mild_success": "He lets you off, though he can't quite hear you.",
            "mild_failure": "He thinks you're mocking him.",
            "failure": "Your gate creaks on its own while you're talking, and it goes on the form.",
            "critical_failure": "You sneeze enormously and a blind over the road shoots up.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Shout at the form",
            "description": "See what happens.",
            "critical_success": "The form folds itself into a neat boat and sails off. He is too impressed to argue.",
            "success": "It flutters out of his hand and he gives up for the day.",
            "mild_success": "It curls at one corner. He leaves in a hurry.",
            "mild_failure": "The form is tougher than that.",
            "failure": "His glasses fall off and he writes that down.",
            "critical_failure": "Every filing cabinet in the town hall springs open, and they know it was you.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"council": "-2"}, "failure": {"council": "-1"}},
        },
    ],
}
