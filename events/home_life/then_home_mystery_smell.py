# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_home_mystery_smell [home_life/after_home_mystery_smell.py]: recreate_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_home_mystery_smell, when "recreate_it" went well.

EVENT = {
    "id": "then_home_mystery_smell",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_home_mystery_smell",
        "option": "recreate_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Signature Scent",
    "description": "You managed to make your own version of the old mystery smell. A visitor has sniffed the air and declared it **exactly what their house is missing**.",
    "options": [
        {
            "label": "Make them a jar",
            "description": "One batch of the usual",
            "critical_success": "Their whole family adores it, and they pay far more than it cost you to make.",
            "success": "They go home delighted and pay you for your trouble.",
            "mild_success": "They take it, though they ask for it a bit weaker.",
            "mild_failure": "The jar leaks in their bag.",
            "failure": "The batch goes wrong and your kitchen pays for it.",
            "critical_failure": "The jar bursts on their new sofa, and you're sent the bill.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Guard the secret",
            "description": "Some smells are personal",
            "critical_success": "Your air of mystery is irresistible, and you are invited everywhere by people hoping to find out.",
            "success": "They respect a secret and leave you a biscuit.",
            "mild_success": "They keep sniffing, but give up.",
            "mild_failure": "They try to guess, for an hour.",
            "failure": "They follow their nose into your laundry basket.",
            "critical_failure": "They tell the town you're hiding something, and they're right: you are.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Open every window",
            "description": "Let the old days go",
            "critical_success": "A sea breeze sweeps through, and the house smells so fresh that you sleep better than you have all year.",
            "success": "Clean air. You hardly miss it.",
            "mild_success": "It fades, apart from one corner.",
            "mild_failure": "A wasp comes in and stays.",
            "failure": "It rains on the windowsill and everything on it.",
            "critical_failure": "The draught slams a door and cracks the pane.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
