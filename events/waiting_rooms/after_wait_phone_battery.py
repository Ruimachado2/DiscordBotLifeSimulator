# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_phone_battery [waiting_rooms/phone_battery.py]: start_a_conversation on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows wait_phone_battery, when "start_a_conversation" went badly.

EVENT = {
    "id": "after_wait_phone_battery",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "wait_phone_battery",
        "option": "start_a_conversation",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Person with the Magazine",
    "description": "Remember the **waiting room chat that went badly**? Someone from that room, who never put their magazine down, is now behind you in the chip shop queue, clearing their throat. They've clearly been thinking about it ever since.",
    "options": [
        {
            "label": "Have another go",
            "description": "Start with something safer.",
            "critical_success": "You get on so well that they buy your supper and tell you about a very good bargain.",
            "success": "A proper chat, at last, about vinegar.",
            "mild_success": "You get as far as the weather.",
            "mild_failure": "You run out of weather to mention.",
            "failure": "They move to the other queue.",
            "critical_failure": "The whole chip shop asks you to be quiet, and the sign has followed you.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Let them speak first",
            "description": "Wait it out bravely.",
            "critical_success": "They say they've been wanting to reply for days, and give you a winning scratch card.",
            "success": "They apologise for the magazine. All is mended.",
            "mild_success": "They say 'hm'. It's progress.",
            "mild_failure": "The silence goes on past your order.",
            "failure": "They read you an article about damp.",
            "critical_failure": "They read you the whole magazine, while your chips go cold.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"health": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Hide behind the pickled eggs",
            "description": "There's a big jar.",
            "critical_success": "From behind the jar you spot money on the floor. It's yours now.",
            "success": "Perfectly hidden. They leave without knowing you were there.",
            "mild_success": "They see your feet, and politely ignore them.",
            "mild_failure": "They talk to the jar, very kindly.",
            "failure": "You knock the jar and catch it, mostly with your face.",
            "critical_failure": "The jar goes over. You go home smelling of vinegar and owing for thirty eggs.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
