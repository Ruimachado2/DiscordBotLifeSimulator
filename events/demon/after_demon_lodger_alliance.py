# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   demon_lodger_alliance [demon/lodger_alliance.py]: start_charging_them_both_rent on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows demon_lodger_alliance, when "start_charging_them_both_rent" went badly.

EVENT = {
    "id": "after_demon_lodger_alliance",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "demon_lodger_alliance",
        "option": "start_charging_them_both_rent",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["demon_haunting", "goose_lodger"]},
    "title": "The Rent Book",
    "description": "You tried **charging Pib and the goose rent**, and what you got back was not money in any useful sense. A second-hand rent book has now appeared on the table, filled in neatly, showing that you're the one in arrears.",
    "options": [
        {
            "label": "Audit the book",
            "description": "Bring a ruler and a strong tea.",
            "critical_success": "You find forty errors, all in their favour, and a fiver used as a bookmark.",
            "success": "You prove the sums are nonsense and the book vanishes in shame.",
            "mild_success": "You clear most of it, and agree you owe one biscuit.",
            "mild_failure": "The numbers move when you look away.",
            "failure": "You add it up and somehow owe more.",
            "critical_failure": "You're so convinced by their sums that you hand over your grocery money.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Start your own book",
            "description": "Two can play at that.",
            "critical_success": "Your book is so thorough that they surrender and tidy the bathroom.",
            "success": "You log every eaten crumb and they go very quiet.",
            "mild_success": "Your book and theirs cancel out, roughly.",
            "mild_failure": "The goose eats your book.",
            "failure": "Pib signs your name in his book, as witness.",
            "critical_failure": "They report you to yourself, and you lose the hearing.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Pay them a button",
            "description": "Settle it and move on.",
            "critical_success": "They're so moved by the gesture that they declare you paid up for life.",
            "success": "They accept the button and tear out the page.",
            "mild_success": "They accept, but ask for a matching one.",
            "mild_failure": "They want the whole coat.",
            "failure": "They frame the button as a deposit on your bedroom.",
            "critical_failure": "They take the button as an admission and send round a bigger bill, which you pay to get some peace.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
