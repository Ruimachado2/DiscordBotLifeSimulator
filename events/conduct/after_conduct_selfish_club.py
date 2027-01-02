# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   conduct_selfish_club [conduct/selfish_offer.py]: pass_the_salt on a win (in 2 to 8 days)
# --- End of story links ---

# Follows conduct_selfish_club, when "pass_the_salt" went well.

EVENT = {
    "id": "after_conduct_selfish_club",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "conduct_selfish_club",
        "option": "pass_the_salt",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["known_selfish"]},
    "title": "The Secret Group",
    "description": "You passed the salt at the Number One Club, and at least one member liked the idea more than they should. A note has arrived with no name: **'Some of us want to try sharing. Cellar. Bring nothing. No, bring something.'**",
    "options": [
        {
            "label": "Bring a big pot of stew",
            "description": "Start with something big.",
            "critical_success": "Eight members weep into their bowls. They insist on paying for the ingredients many times over.",
            "success": "They share the ladle without a fight. It's a beautiful thing.",
            "mild_success": "They share, but count the dumplings.",
            "mild_failure": "One takes the whole pot home.",
            "failure": "The rest of the club bursts in during second helpings.",
            "critical_failure": "Stew goes everywhere and they each bill you for their trousers.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": 20},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Charge a joining fee",
            "description": "You can't help it.",
            "critical_success": "They pay gladly, and call it the most shared money they've ever handed over.",
            "success": "A neat little sum, and nobody complains.",
            "mild_success": "Only two of them pay.",
            "mild_failure": "They pay in salt.",
            "failure": "They see what you did and write it in the meeting notes.",
            "critical_failure": "They all set up rival groups and charge you.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "selfish",
        },
        {
            "label": "Teach them to take turns",
            "description": "Begin with a single spoon.",
            "critical_success": "By the end of the night they're holding doors for each other, and you feel you've changed the world by a teaspoon.",
            "success": "They manage a whole round without taking anyone to court.",
            "mild_success": "Three turns, then a short sulk.",
            "mild_failure": "Nobody will go second.",
            "failure": "They take turns at shouting.",
            "critical_failure": "They practise on your coat.",
            "effects": {"intelligence": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
    ],
}
