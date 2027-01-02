# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_party_outfit [charity_shop/party_outfit.py]: trust_the_blazer on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows thrift_party_outfit, when "trust_the_blazer" went badly.

EVENT = {
    "id": "after_thrift_party_outfit",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "thrift_party_outfit",
        "option": "trust_the_blazer",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Ticket in the Blazer",
    "description": "Trusting that charity shop blazer did you no favours at the party. You were about to give it back when you found **a raffle ticket** sewn into the collar, and the draw is today.",
    "options": [
        {
            "label": "Claim the prize",
            "description": "In the blazer, for luck.",
            "critical_success": "First prize: a food basket the size of a wheelbarrow and an envelope stuffed with cash. All is forgiven.",
            "success": "You win a decent sum. The blazer looks pleased with itself.",
            "mild_success": "You win a bottle of bath salts.",
            "mild_failure": "You win the very blazer you're wearing.",
            "failure": "The number's a six, not a nine.",
            "critical_failure": "The ticket's stolen property, and there's a fine for the confusion.",
            "critical_success_effects": {"money": 400},
            "effects": {"money": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Take it to the shop",
            "description": "It's theirs, really.",
            "critical_success": "The shop volunteer shares the prize with you and also gives you a coat that actually fits.",
            "success": "They're delighted, and let you choose first from next week's new clothes.",
            "mild_success": "They thank you and put the blazer straight back out.",
            "mild_failure": "They say there are no returns, ticket or not.",
            "failure": "You're asked to take three more blazers to make up for it.",
            "critical_failure": "They think you sewed it in as a trick.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Fix the blazer first",
            "description": "New buttons, some fresh air, another try.",
            "critical_success": "It comes up so well that you wear it out again and can't move for compliments.",
            "success": "You've fixed it neatly. It almost suits you.",
            "mild_success": "Better, though still a bit much.",
            "mild_failure": "You sew your own sleeve shut.",
            "failure": "The smell wins.",
            "critical_failure": "It comes apart in the wash and takes everything else with it.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
