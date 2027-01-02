# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_freak_runaway_wheelie_bin [freak_accidents/after_freak_runaway_wheelie_bin.py]: return_it_to_its_owner on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_freak_runaway_wheelie_bin, when "return_it_to_its_owner" went badly.

EVENT = {
    "id": "then_freak_runaway_wheelie_bin",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_freak_runaway_wheelie_bin",
        "option": "return_it_to_its_owner",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Collection Day",
    "description": "Trying to **give that wheelie bin back** went badly. It's collection day now, and the bin men will not empty it without a name. They are all looking at you.",
    "options": [
        {
            "label": "Claim it as yours",
            "description": "Take on the responsibility.",
            "critical_success": "It's emptied with a big swing, and stuck in the bottom is an envelope of forgotten cash.",
            "success": "Emptied, rinsed and yours. It seems pleased.",
            "mild_success": "They will only empty half of it, on principle.",
            "mild_failure": "It turns out to have someone else's old carpet in it.",
            "failure": "It turns out there are old unpaid bin charges, and now they are yours.",
            "critical_failure": "It tips itself over your feet the moment it's officially yours.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Invent an owner",
            "description": "Mr B. In, perhaps.",
            "critical_success": "They believe in Mr In completely and send him a calendar.",
            "success": "They write it down and empty it. Easy.",
            "mild_success": "They write it down with a long, slow look.",
            "mild_failure": "They ask to meet him.",
            "failure": "The name you give belongs to the foreman.",
            "critical_failure": "The council opens a file on Mr In, and the arrears come to your door.",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": 20},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Let it speak for itself",
            "description": "Step back and see.",
            "critical_success": "The bin rolls to the lorry, tips its own lid and gets a round of applause from the whole crew.",
            "success": "It trundles off and joins the queue on its own.",
            "mild_success": "It goes halfway and waits for you to encourage it.",
            "mild_failure": "It just stands there, lid open, looking at you.",
            "failure": "It rolls behind you and hides.",
            "critical_failure": "It charges the lorry and the crew refuse to visit the street for a fortnight.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-S", "stress": 15},
            "standing": {"critical_failure": {"neighbours": "-2"}},
        },
    ],
}
