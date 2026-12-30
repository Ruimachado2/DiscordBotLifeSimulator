# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_deckchair_ambush [freak_accidents/deckchair_ambush.py]: return_it_and_demand_a_refund on a loss (in 2 to 8 days)
# May book:
#   then_freak_deckchair_ambush [freak_accidents/then_freak_deckchair_ambush.py]: write_back_sternly on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_deckchair_ambush, when "return_it_and_demand_a_refund" went badly.

EVENT = {
    "id": "after_freak_deckchair_ambush",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_deckchair_ambush",
        "option": "return_it_and_demand_a_refund",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "A Letter From the Deckchair Guild",
    "description": "You **demanded a refund on that deckchair** and came off worst. A striped envelope has arrived from the Guild of Seaside Seating. It wishes to discuss your attitude.",
    "options": [
        {
            "label": "Attend the Guild course",
            "description": "Learn the hinges.",
            "critical_success": "You pass with full stripes and can now open any chair with one foot. The Guild weeps.",
            "success": "You learn all seventeen hinges and earn a little badge.",
            "mild_success": "You pass, but only the folding half.",
            "mild_failure": "You spend the day trapped in exhibit one.",
            "failure": "You fail the practical in front of a school trip.",
            "critical_failure": "The exam chair snaps shut and you are charged for repairing it.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Write back sternly",
            "description": "You have rights.",
            "critical_success": "Your letter is so fierce that the Guild sends your money back, with a hamper.",
            "success": "They back down, politely, in striped ink.",
            "mild_success": "You agree to disagree.",
            "mild_failure": "They reply with eleven pages about hinges.",
            "failure": "They write again, and this one is laminated.",
            "critical_failure": "A man in a striped blazer arrives to read you the reply aloud and fine you.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Send a sincere apology",
            "description": "Let it lie.",
            "critical_success": "The Guild is so touched that they send you a free chair that opens by itself.",
            "success": "Apology accepted. All is calm on the sea front.",
            "mild_success": "Accepted, with a small note: 'we will see'.",
            "mild_failure": "They ask you to apologise to the chair as well.",
            "failure": "They frame your apology where everyone can see it.",
            "critical_failure": "The chair rejects your apology and is delivered to you to sort out.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "kind",
        },
    ],
}
