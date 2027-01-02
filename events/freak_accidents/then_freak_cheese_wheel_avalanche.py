# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_freak_cheese_wheel_avalanche [freak_accidents/after_freak_cheese_wheel_avalanche.py]: bring_a_cheeseboard on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_freak_cheese_wheel_avalanche, when "bring_a_cheeseboard" went well.

EVENT = {
    "id": "then_freak_cheese_wheel_avalanche",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_freak_cheese_wheel_avalanche",
        "option": "bring_a_cheeseboard",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Catering for the Committee",
    "description": "Your **cheeseboard at the market inquiry** went down so well that the committee has written again. They are holding their summer meeting, and they wonder if you could 'do the food, as before'.",
    "options": [
        {
            "label": "Do a grander board",
            "description": "Six cheeses and a grape ladder.",
            "critical_success": "They vote you a generous fee before they have finished chewing, with no argument at all.",
            "success": "Every crumb goes. They are delighted and pay for the cheese.",
            "mild_success": "It goes well, though the written notes of the meeting say there were not enough crackers.",
            "mild_failure": "The soft cheese melts and runs away in the heat.",
            "failure": "You trip on the hall step and serve it in a heap.",
            "critical_failure": "The wheel you bought for the centrepiece gets away down the hill again.",
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Make it sandwiches",
            "description": "Keep it simple.",
            "critical_success": "The chairman calls them the finest egg and cress of his public life.",
            "success": "Neat triangles, no complaints.",
            "mild_success": "Fine, though the corners curl.",
            "mild_failure": "They had hoped for cheese and say so.",
            "failure": "The filling slides out on to the meeting papers.",
            "critical_failure": "You use the same knife for the fish paste and the jam. The meeting is abandoned.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Ask to join the committee",
            "description": "If you're always there anyway.",
            "critical_success": "You're voted on at once and given a sash and first pick of the free samples.",
            "success": "They let you in as Snack Member, with a vote on biscuits.",
            "mild_success": "You're allowed to watch from a small chair.",
            "mild_failure": "There is a waiting list, and the honey man is ahead of you.",
            "failure": "They remember the avalanche and go quiet.",
            "critical_failure": "You're put on the committee for drains, for life.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
    ],
}
