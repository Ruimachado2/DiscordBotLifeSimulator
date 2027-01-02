# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_ghost_loyalty_card [supernatural/ghost_loyalty_card.py]: buy_it_a_biscuit on a loss (in 2 to 8 days)
# May book:
#   then_super_ghost_loyalty_card [supernatural/then_super_ghost_loyalty_card.py]: apologise_with_proper_shortbread on a win (in 2 to 8 days)
# --- End of story links ---

# Follows super_ghost_loyalty_card, when "buy_it_a_biscuit" went badly.

EVENT = {
    "id": "after_super_ghost_loyalty_card",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_ghost_loyalty_card",
        "option": "buy_it_a_biscuit",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Wrong Biscuit",
    "description": "**Your biscuit for the loyalty card ghost went down very badly.** This morning there's a complaint slip waiting at the coffee shop, in your name, and the barista is pretending to polish one spoon.",
    "options": [
        {
            "label": "Apologise with proper shortbread",
            "description": "Do it right this time.",
            "critical_success": "The shortbread vanishes to a happy sigh, and your next coffee arrives already stamped and free.",
            "success": "It's accepted. The shop warms up and the barista looks very relieved.",
            "mild_success": "Most of it goes. A corner is left to show it's still a bit upset.",
            "mild_failure": "It's the right biscuit in the wrong tin, apparently.",
            "failure": "The shortbread comes back in crumbs, arranged into the word 'late'.",
            "critical_failure": "The whole tray lifts off and rains down on the queue. You buy the lot.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Answer the complaint in writing",
            "description": "There is a box for your comments.",
            "critical_success": "Your reply is so courteous that the slip turns into a voucher.",
            "success": "The slip is stamped 'resolved' by no hand you can see.",
            "mild_success": "It accepts your apology but says you spelt something wrong.",
            "mild_failure": "You run out of space and finish on a napkin, which is ignored.",
            "failure": "A second slip arrives, about your tone.",
            "critical_failure": "Your comments box fills with cold flat white and overflows onto your shoes.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Find a new coffee shop",
            "description": "Fresh start, fresh card.",
            "critical_success": "The new place is warm, cheerful and utterly unhaunted, and the first cup is free.",
            "success": "A nice little café with no draughts at all.",
            "mild_success": "The coffee is fine, though you keep glancing over your shoulder.",
            "mild_failure": "The new café is much further away and shuts early.",
            "failure": "Your new card already has one mysterious stamp.",
            "critical_failure": "The ghost has got there first and told them everything.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
