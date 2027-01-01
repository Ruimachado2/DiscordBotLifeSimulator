# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_cheese_wheel_avalanche [freak_accidents/cheese_wheel_avalanche.py]: help_the_cheese_man on a win (in 2 to 8 days)
# --- End of story links ---

# Follows freak_cheese_wheel_avalanche, when "help_the_cheese_man" went well.

EVENT = {
    "id": "after_freak_cheese_wheel_avalanche_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_cheese_wheel_avalanche",
        "option": "help_the_cheese_man",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Mind My Cheeses",
    "description": "You helped the cheese man when his wheels went rolling down the high street, and he hasn't forgotten it. He has to see a man about a rind, and there's **nobody else he'd trust with the stall**.",
    "options": [
        {
            "label": "Sell like a professional",
            "description": "Cry your wares.",
            "critical_success": "You sell out by noon and he shares the takings, very generously.",
            "success": "A cracking morning's trade and a fair day's pay.",
            "mild_success": "You sell a fair bit and get a wedge for your trouble.",
            "mild_failure": "You give away too many samples.",
            "failure": "You muddle the prices and he has to make up the difference out of your share.",
            "critical_failure": "A wheel gets loose again and you pay for the smashed window.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Stack them properly",
            "description": "Make sure it can never happen again.",
            "critical_success": "Your cheese pyramid is so sound that architects stop to sketch it.",
            "success": "Solid, safe and rather handsome.",
            "mild_success": "It holds, with one wedge under a corner.",
            "mild_failure": "It takes all morning and no cheese is sold.",
            "failure": "A small slide. You save it with your shins.",
            "critical_failure": "The pyramid goes. So does the high street.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"health": -15},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Sample the stock",
            "description": "Somebody has to check the quality.",
            "critical_success": "Your blissful face draws a crowd and they buy everything. He calls you a genius.",
            "success": "A delicious, lazy morning.",
            "mild_success": "You eat a bit more than is polite.",
            "mild_failure": "He weighs what's left and sighs.",
            "failure": "You eat the competition entry.",
            "critical_failure": "You're found asleep in a ring of rinds, very unwell, and have to pay for the lot.",
            "critical_failure_effects": {"health": -15},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": -90},
        },
    ],
}
