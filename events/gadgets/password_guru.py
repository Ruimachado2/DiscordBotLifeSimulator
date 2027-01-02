# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_prove_youre_you [gadgets/prove_youre_you.py]: make_up_a_long_one on a win (in 2 days)
# --- End of story links ---

# The Keeper of the Passwords

EVENT = {
    "id": "tech_password_guru",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Keeper of the Passwords",
    "description": (
        "People have heard about your enormous password. A small queue has formed, each of "
        "them locked out of something and holding a phone out hopefully."
    ),
    "after": {
        "event": "tech_prove_youre_you",
        "option": "make_up_a_long_one",
        "outcome": "win",
        "in_days": 2,
    },
    "options": [
        {
            "label": "Help them all",
            "conduct": "kind",
            "description": "With great memory comes great duty.",
            "critical_success": "You unlock thirty accounts, one wedding album and a pensioner's recipe collection. They insist on collecting money for you.",
            "success": "Everyone gets back in. You're thanked with biscuits and coins.",
            "mild_success": "You sort most of them. One man is beyond help.",
            "mild_failure": "Nobody knows their own mother's maiden name. It takes all day.",
            "failure": "You lock a woman out of her own heating.",
            "critical_failure": "You reset the parish council's account and are now, legally, the parish council.",
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Charge per unlock",
            "description": "Genius isn't free.",
            "critical_success": "Business booms. You run a tidy afternoon's trade from a folding chair.",
            "success": "A steady stream of coins and grumbles.",
            "mild_success": "A few pay up. Most suddenly remember their passwords.",
            "mild_failure": "The queue melts away when you mention money.",
            "failure": "A dissatisfied customer wants their money back, and then some.",
            "critical_failure": "The council spots your folding chair and fines you for trading without a licence.",
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
            "checks": {"social": 1},
            "effects": {"money": "+S"},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Teach them your method",
            "description": "Give a man a password...",
            "critical_success": "The whole street now speaks in passwords. They've named a turnip after you.",
            "success": "They leave inspired, muttering about capitals.",
            "mild_success": "One of them gets it. The others nod politely.",
            "mild_failure": "Your lesson runs long and people drift off.",
            "failure": "They all choose your password, which rather spoils it.",
            "critical_failure": "They forget their new ones at once and are back in a bigger queue by teatime.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "sets": {"flags": ["mood_inspired"]},
        },
    ],
}
