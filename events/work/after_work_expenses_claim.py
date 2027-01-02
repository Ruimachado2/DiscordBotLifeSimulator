# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_expenses_claim [work/expenses_claim.py]: explain_the_pigeon on a win (in 2 to 8 days)
# --- End of story links ---

# Follows work_expenses_claim, when "explain_the_pigeon" went well.

EVENT = {
    "id": "after_work_expenses_claim",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_expenses_claim",
        "option": "explain_the_pigeon",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "The Pigeon Returns",
    "description": "Your **story about the pigeon** was believed, and possibly read by the pigeon. It's on your doorstep with a crumpled receipt in its beak, clearly expecting you to claim the money back.",
    "options": [
        {
            "label": "Take on its claim",
            "description": "Someone has to represent the bird.",
            "critical_success": "The claim is so well argued that you're both paid, with interest.",
            "success": "You get the pigeon its eighty pence and a small fee for yourself.",
            "mild_success": "You get it half.",
            "mild_failure": "The receipt is from 2009.",
            "failure": "The pigeon says you handled it badly.",
            "critical_failure": "The claim is judged so badly that you're ordered to repay every crumb the pigeon ever ate.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S", "success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Pay it yourself",
            "description": "It's only a sandwich.",
            "critical_success": "The pigeon is so grateful that it brings you a dropped tenner the next morning.",
            "success": "It coos and leaves, satisfied.",
            "mild_success": "It takes the money and one of your chips.",
            "mild_failure": "It expects this weekly.",
            "failure": "It tells other pigeons.",
            "critical_failure": "Forty pigeons arrive with receipts. You pay for a great many sandwiches.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Refuse, with paperwork",
            "description": "No VAT receipt, no money.",
            "critical_success": "It's so impressed by how careful you are that it goes off and comes back with a valid one, and a tip.",
            "success": "It accepts your decision and walks away proudly.",
            "mild_success": "It leaves, muttering.",
            "mild_failure": "It sits on the form until you give up.",
            "failure": "It complains, while sitting on your head.",
            "critical_failure": "It takes the matter to its friends, and your washing pays the price.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
