# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_proof_of_address [bureaucracy/proof_of_address.py]: pay_a_man_outside_to_fix_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows admin_proof_of_address, when "pay_a_man_outside_to_fix_it" went well.

EVENT = {
    "id": "after_admin_proof_of_address_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "admin_proof_of_address",
        "option": "pay_a_man_outside_to_fix_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "His Own Three Proofs",
    "description": "The man outside got your three proofs through the council. Today he comes up to you quietly: he's been asked for **three proofs of his own**, and he mostly lives on that bench.",
    "options": [
        {
            "label": "Vouch for him",
            "description": "You've seen the bench",
            "critical_success": "Your statement is so moving that the council gives him a brass plate and you a small reward.",
            "success": "They accept it. The bench is officially his address.",
            "mild_success": "They accept it as one proof. Two to go.",
            "mild_failure": "They ask what the bench's postcode is.",
            "failure": "They ask you for three proofs that you know him.",
            "critical_failure": "They declare the bench unfit and bill you as his sponsor.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Post him some letters",
            "description": "Address: The Bench",
            "critical_success": "The postie delivers all three with a straight face. He frames one and buys you chips.",
            "success": "The letters arrive and count. He's delighted.",
            "mild_success": "Two arrive. The third is somewhere in the sorting.",
            "mild_failure": "The rain gets to them first.",
            "failure": "A gull takes the lot.",
            "critical_failure": "The postie demands proof the bench is expecting post.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_success": "-XS", "success": "-XS", "mild_success": "-XS"},
        },
        {
            "label": "Offer a pizza menu",
            "description": "Share your spare documents",
            "critical_success": "Your menu has his bench ringed on it in biro. It's the most surprising thing they've ever seen.",
            "success": "It counts as the surprising one. He's thrilled.",
            "mild_success": "They take the menu and keep it for lunch.",
            "mild_failure": "They spot your name on the fine.",
            "failure": "The menu is out of date and so, they say, is he.",
            "critical_failure": "They think you're both doing a scam, and you spend the day explaining.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
            "standing": {"critical_failure": {"council": "-1"}},
        },
    ],
}
