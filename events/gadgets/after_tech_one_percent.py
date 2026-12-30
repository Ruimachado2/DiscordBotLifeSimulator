# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_one_percent [gadgets/one_percent.py]: beg_for_a_charger on a win (in 2 to 8 days)
# May book:
#   then_tech_one_percent [gadgets/then_tech_one_percent.py]: lend_your_charger on a win (in 2 to 8 days)
# --- End of story links ---

# Follows tech_one_percent, when "beg_for_a_charger" went well.

EVENT = {
    "id": "after_tech_one_percent",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "tech_one_percent",
        "option": "beg_for_a_charger",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Somebody Else's One Per Cent",
    "description": "Not long ago a kind soul lent you power when your phone was on one per cent. Today a flustered stranger hurries up to you, **holding a dying phone** and looking hopeful.",
    "options": [
        {
            "label": "Lend your charger",
            "description": "Pass it on.",
            "critical_success": "They turn out to be splendid company and send you a hamper.",
            "success": "You save their afternoon and feel splendid.",
            "mild_success": "It charges slowly, and you have a nice enough wait.",
            "mild_failure": "They talk loudly about their bunions the whole time.",
            "failure": "They wander off with the charger still attached.",
            "critical_failure": "Their phone does something to your charger that leaves it smoking.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S", "failure": "-S"},
        },
        {
            "label": "Find them a socket",
            "description": "Lead the quest.",
            "critical_success": "You find a secret socket behind a pillar and become a local hero.",
            "success": "You find one at the library and they're hugely grateful.",
            "mild_success": "You find one that works if somebody holds it.",
            "mild_failure": "Every socket in town seems to be behind a sofa.",
            "failure": "You lead them to a painted-on socket.",
            "critical_failure": "You both end up lost with two flat phones.",
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Pretend your bag is empty",
            "description": "You have your own battery to think of.",
            "critical_success": "Someone else helps them at once, and you enjoy a fully charged, carefree day.",
            "success": "They move on cheerfully. No harm done.",
            "mild_success": "They move on, though you feel a small pang.",
            "mild_failure": "Your charger falls out of your bag as you say it.",
            "failure": "They turn up everywhere you go for the rest of the day, still on one per cent.",
            "critical_failure": "Your own phone dies of what can only be called justice.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "selfish",
        },
    ],
}
