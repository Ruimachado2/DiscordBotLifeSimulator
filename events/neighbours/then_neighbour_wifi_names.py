# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_neighbour_wifi_names [neighbours/after_neighbour_wifi_names.py]: reply_by_network_name on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_neighbour_wifi_names, when "reply_by_network_name" went badly.

EVENT = {
    "id": "then_neighbour_wifi_names",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_neighbour_wifi_names",
        "option": "reply_by_network_name",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Knocker Returns",
    "description": "You came off worse in the battle of the network names. This morning there's a new one: **BEST OF THREE?**",
    "options": [
        {
            "label": "Accept the rematch",
            "description": "Sharpen your wit",
            "critical_success": "Your final name is so brilliant that they concede in writing and push a fiver under your door.",
            "success": "You take the series, fair and square.",
            "mild_success": "You draw, and both seem happy.",
            "mild_failure": "Your joke needs explaining.",
            "failure": "You spell it wrong.",
            "critical_failure": "Your router gives up under the strain, and a new one costs money.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Challenge them face to face",
            "description": "Away from the computer",
            "critical_success": "They turn out to be shy and lovely, and you spend the evening laughing over a takeaway they insist on paying for.",
            "success": "A handshake and a new friend.",
            "mild_success": "A polite, awkward truce.",
            "mild_failure": "They won't open the door.",
            "failure": "They have practised for this.",
            "critical_failure": "You knock so hard that the knocker comes off.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Name yours YOU WIN",
            "description": "A graceful surrender",
            "critical_success": "They're so surprised that they rename theirs NO, YOU DO, and bring round a cake.",
            "success": "The war is over.",
            "mild_success": "They accept, a bit smugly.",
            "mild_failure": "They reply WE KNOW.",
            "failure": "They rename theirs after your surrender, with exclamation marks.",
            "critical_failure": "The whole road joins in, and every list on the street mocks you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "kind",
        },
    ],
}
