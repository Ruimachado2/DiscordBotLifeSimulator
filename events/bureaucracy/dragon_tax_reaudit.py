# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_dragon_tax_audit [bureaucracy/dragon_tax_audit.py]: hire_an_accountant on extreme failure (in 7 days)
# --- End of story links ---

# The Tax Dragon Returns

EVENT = {
    "id": "admin_dragon_tax_reaudit",
    "title": "The Tax Dragon Returns",
    "description": (
        "It's been a week, and Mr Smouldersby is back on your sofa. He "
        "looks unwell. Your accounts are still inside him, along with one "
        "accountant's briefcase.\n\n"
        "'We shall have to start again,' he rumbles, and hiccups a small "
        "brass buckle onto the carpet."
    ),
    "after": {
        "event": "admin_dragon_tax_audit",
        "option": "hire_an_accountant",
        "outcome": "critical_failure",
        "in_days": 7,
    },
    "stages": ["adult", "senior"],
    "options": [
        {
            "label": "Do your accounts again from memory",
            "description": "How hard can one year be?",
            "critical_success": "You remember every penny, in order, with dates. Mr Smouldersby weeps a little and finds that he owes you.",
            "success": "Your memory holds up. He stamps the new accounts and leaves to lie down.",
            "mild_success": "You remember most of it. He lets the rest go, mainly because of his stomach.",
            "mild_failure": "You remember your lunches in great detail and your earnings not at all. He fines you a bit.",
            "failure": "Your figures don't add up. He fines you, then fines you again for the arithmetic.",
            "critical_failure": "You confidently declare three incomes you have never had. He taxes all of them.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"money": "-M", "stress": "+M"},
            "critical_success_effects": {"money": 600},
        },
        {
            "label": "Point out that he ate the evidence",
            "description": "Politely. From across the room.",
            "critical_success": "He is so ashamed that he closes your file for good and pays for the briefcase himself.",
            "success": "He goes a bit pink for a green inspector and agrees to call it settled.",
            "mild_success": "He admits to eating some of it, and only audits the rest.",
            "mild_failure": "He says it was a tax-deductible snack and carries on, crossly.",
            "failure": "He calls that 'obstructing an inspector with his own lunch' and writes you a fine.",
            "critical_failure": "He is deeply offended, sets fire to the curtains and writes you the biggest fine he has a box for.",
            "checks": {"social": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"money": "-L", "stress": "+M"},
        },
        {
            "label": "Wait for the briefcase to come back up",
            "description": "It has to come out some time.",
            "critical_success": "Out it comes, unharmed, with the accountant's sandwiches still fresh. Everything balances.",
            "success": "After a long afternoon he coughs up the briefcase. The accounts are soggy but correct.",
            "mild_success": "Half the accounts come back. He agrees to guess the other half kindly.",
            "mild_failure": "Only the calculator comes back. It now does sums in smoke.",
            "failure": "He coughs up a ball of ash and charges you for the wait.",
            "critical_failure": "He sneezes fire all over the sofa, with you on it. No briefcase appears.",
            "checks": {"health": 1},
            "money_lost": {"failure": "-XS"},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-M", "stress": "+M"},
        },
        {
            "label": "Offer him something for his stomach",
            "description": "A very large packet of indigestion tablets.",
            "critical_success": "It's the first relief he's had in three hundred years. He tears up your file and calls you a friend of the Revenue.",
            "success": "He feels much better and signs off your accounts without reading them.",
            "mild_success": "He feels a bit better and only reads every other page.",
            "mild_failure": "The tablets fizz. So does he. The audit carries on through the bubbles.",
            "failure": "He thinks you're trying to poison an officer and adds it to your bill.",
            "critical_failure": "He swallows the whole packet, box and all, and bills you for the box.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-L", "money": "-S"},
        },
    ],
}
