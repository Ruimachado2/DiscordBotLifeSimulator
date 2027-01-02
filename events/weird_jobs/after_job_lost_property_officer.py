# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_lost_property_officer [weird_jobs/lost_property.py]: keep_the_nicest_lost_things_for_yourself on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows job_lost_property_officer, when "keep_the_nicest_lost_things_for_yourself" went badly.

EVENT = {
    "id": "after_job_lost_property_officer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "job_lost_property_officer",
        "option": "keep_the_nicest_lost_things_for_yourself",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "Claimed at Last",
    "description": "**The lost property you helped yourself to** at the station has an owner with a long memory. A very neat letter asks you to meet by the clock, bringing 'the item, and an explanation'.",
    "options": [
        {
            "label": "Own up and return it",
            "description": "Bow your head.",
            "critical_success": "They're so touched by your honesty that they insist you keep it, and tip you.",
            "success": "They accept it, and your apology.",
            "mild_success": "They take it back and give you a long look.",
            "mild_failure": "They say it's in much worse condition now, and charge you for it.",
            "failure": "It's not their item. Now there are two cross people, and you pay both to go away.",
            "critical_failure": "The whole queue from that day turns out, each missing something, and each wanting to be paid for it.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"mild_failure": "-S", "failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Buy a replacement",
            "description": "Close enough, surely.",
            "critical_success": "Your replacement is far better and they pay you the difference.",
            "success": "They can't tell, and are delighted.",
            "mild_success": "They can tell, but they rather like it.",
            "mild_failure": "It still has the price tag on.",
            "failure": "It's for the wrong hand, foot or head.",
            "critical_failure": "The replacement falls apart in their arms and they bill you for both.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-M",
                "critical_failure": "-L",
            },
        },
        {
            "label": "Send your regrets",
            "description": "Be very busy somewhere else.",
            "critical_success": "They never turn up either. The only one left waiting is the clock.",
            "success": "They give up after an hour and forget about it.",
            "mild_success": "A second letter arrives, politely.",
            "mild_failure": "They wait at your door instead.",
            "failure": "They put up posters with a surprisingly good drawing of you.",
            "critical_failure": "They turn up with the station announcer, who reads out the whole thing over a loudspeaker.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "selfish",
        },
    ],
}
