# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wager_offer [wager/offer.py]: tell_him_to_mind_his_own_business on a win (in 2 to 8 days)
# --- End of story links ---

# Follows wager_offer, when "tell_him_to_mind_his_own_business" went well.

EVENT = {
    "id": "after_wager_offer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "wager_offer",
        "option": "tell_him_to_mind_his_own_business",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"cast": {"neighbour": "met"}},
    "title": "Mr Pemberton Needs a Subject",
    "description": "Since **you told him to mind his own business**, Mr Pemberton has had a notebook and nothing to put in it. He's now drawing a graph about a snail, and he'd like you to bet against him.",
    "options": [
        {
            "label": "Back the snail",
            "description": "Ten pence on the little one.",
            "critical_success": "Your snail wins easily. Mr Pemberton pays up with tears of pure joy.",
            "success": "Your snail wins by the tip of its nose, or whatever snails have.",
            "mild_success": "It's a draw, after a very long afternoon.",
            "mild_failure": "Your snail stops for lettuce.",
            "failure": "Your snail goes backwards.",
            "critical_failure": "His snail wins and then yours is found to be a pebble. He frames the graph.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S", "success": "+XS"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Referee it instead",
            "description": "Somebody has to be fair.",
            "critical_success": "You're so careful and fair that he makes you official judge of all things, with a small fee.",
            "success": "A clean race and a grateful neighbour.",
            "mild_success": "You miss the finish, but call it sensibly.",
            "mild_failure": "He disputes your ruler.",
            "failure": "You step near one of the snails, and now there are questions to answer.",
            "critical_failure": "You're found to have been asleep, and both snails lodge complaints through him.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "standing": {"success": {"neighbours": "+1"}, "critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Sell him a better graph",
            "description": "Proper pens and a ruler.",
            "critical_success": "He's overjoyed and pays generously for three colours.",
            "success": "A neat profit and a happy man.",
            "mild_success": "He buys the red pen only.",
            "mild_failure": "He says your lines aren't as straight as his.",
            "failure": "The pens leak all over his notebook.",
            "critical_failure": "He measures your graph, finds it wrong and wants money for the snail.",
            "effects": {"money": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
    ],
}
