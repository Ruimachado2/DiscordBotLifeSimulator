# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_queue_sensor [inventions/queue_sensor.py]: sell_it_to_the_supermarket on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows invent_queue_sensor, when "sell_it_to_the_supermarket" went badly.

EVENT = {
    "id": "after_invent_queue_sensor",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "invent_queue_sensor",
        "option": "sell_it_to_the_supermarket",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Dave at the Door",
    "description": "The supermarket didn't want your queue sensor. But Dave, the man who tells people which till to use, has heard all about it. He's at your door, looking **worried for his job**.",
    "options": [
        {
            "label": "Reassure him over tea",
            "description": "No gadget could replace a Dave",
            "critical_success": "Dave cheers up no end and gets you his staff vouchers as a thank you.",
            "success": "He leaves happy, with a biscuit.",
            "mild_success": "He feels better, then worse, then better.",
            "mild_failure": "He doesn't believe you and asks to see the shed.",
            "failure": "He cries into the sugar bowl.",
            "critical_failure": "He decides you're plotting with the self-service tills and tells the whole shop.",
            "effects": {"happiness": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Race him",
            "description": "Gadget against man",
            "critical_success": "You build a new sensor overnight and it beats him by a whisker. A rival shop buys the design at once.",
            "success": "A fine contest and a narrow win. There's a small bet in it for you.",
            "mild_success": "A dead heat. You shake hands.",
            "mild_failure": "Dave wins easily. He knows who's buying coupons.",
            "failure": "The new sensor beeps at Dave and nothing else.",
            "critical_failure": "Trolleys collide, a tower of tins goes over and you're asked to pay for the dents.",
            "effects": {"intelligence": "+S", "money": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Learn his secrets",
            "description": "Ask him how he does it",
            "critical_success": "Dave teaches you to read a queue like a book. You'll never wait long again.",
            "success": "Good tips, chiefly about men with coins.",
            "mild_success": "You learn one tip: avoid Saturdays.",
            "mild_failure": "He talks about his feet for an hour.",
            "failure": "His method can't be taught. He shrugs a lot.",
            "critical_failure": "You practise on strangers' trolleys and are escorted out.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
