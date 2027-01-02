# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_self_checkout_standoff [money_madness/self_checkout_standoff.py]: walk_away_leaving_the_basket on a win (in 2 to 8 days)
# --- End of story links ---

# Follows money_self_checkout_standoff, when "walk_away_leaving_the_basket" went well.

EVENT = {
    "id": "after_money_self_checkout_standoff_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_self_checkout_standoff",
        "option": "walk_away_leaving_the_basket",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Abandoned Basket",
    "description": "You **walked away from the self-checkout** and just left your basket there. On your next visit, the assistant waves you over: she has kept it behind the counter ever since.",
    "options": [
        {
            "label": "Pay for it now",
            "description": "Face the basket",
            "critical_success": "She's so grateful for any kindness after that week that she gives you her staff discount and the basket's contents half price.",
            "success": "You pay at her till, have a friendly word and leave with everything.",
            "mild_success": "You pay, but the milk has turned and you only notice at home.",
            "mild_failure": "The machine lights up as you pass and everyone looks.",
            "failure": "You're charged for the lot twice.",
            "critical_failure": "The bag bursts in the doorway, eggs first.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-M",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Deny all knowledge",
            "description": "Never seen that basket",
            "critical_success": "She shrugs and gives you everything for free, just to get rid of it.",
            "success": "She half believes you and puts it all back on the shelves.",
            "mild_success": "She gives you a long look but lets it go.",
            "mild_failure": "She points at your name on the shopping list inside.",
            "failure": "There is a video. She plays it and describes everything you did.",
            "critical_failure": "Your face goes on the wall by the door for all to admire.",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
        },
        {
            "label": "Help her fix the machine",
            "description": "The real enemy is the machine",
            "critical_success": "You find the loose wire, the queue applauds and the manager rewards you with vouchers.",
            "success": "Together, you get the machine working. She saves you a cake at closing time.",
            "mild_success": "It works as long as you stand beside it.",
            "mild_failure": "It asks you to place yourself in the bagging area.",
            "failure": "You both get stuck in a long argument with a recorded voice.",
            "critical_failure": "Sparks fly, the lights go out and you're sent a repair bill.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
