# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_alien_door_to_door_hoover [alien_abduction/after_alien_door_to_door_hoover.py]: invite_it_in_for_tea on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_alien_door_to_door_hoover, when "invite_it_in_for_tea" went well.

EVENT = {
    "id": "then_alien_door_to_door_hoover",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_alien_door_to_door_hoover",
        "option": "invite_it_in_for_tea",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Tea Stop",
    "description": "You **invited the Hoovermatic salesperson in for tea**, and it has told its friends. A short, polite queue of intergalactic salesbeings now stretches from your step, each holding a suitcase.",
    "options": [
        {
            "label": "Put the kettle on",
            "description": "Everyone gets a cup, nobody gets a sale.",
            "critical_success": "They're so moved that they leave you a heap of free samples and a self-warming teapot lid.",
            "success": "A merry, crowded afternoon. You learn a great deal about moon polish.",
            "mild_success": "Nice enough, though you run out of cups by the fourth.",
            "mild_failure": "The one selling biscuits eats all of yours.",
            "failure": "They all demonstrate at once.",
            "critical_failure": "One sells you a subscription while you're pouring.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Charge for refreshments",
            "description": "This is a café now.",
            "critical_success": "They pay in shiny space coins that the bank, amazingly, accepts.",
            "success": "A steady trade in tea and buns.",
            "mild_success": "They pay, mostly in vouchers.",
            "mild_failure": "They try to pay in carpet shampoo.",
            "failure": "The milk goes off and they want their money back.",
            "critical_failure": "Your kettle gives up and you must buy another.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Hang a sign: tea's off",
            "description": "Kind but firm.",
            "critical_success": "They take it so well that they send a thank-you card for your honesty.",
            "success": "They nod, pick up their cases and drift off.",
            "mild_success": "Most go. One waits with a flask of its own.",
            "mild_failure": "They read it as an invitation to coffee.",
            "failure": "They camp on the lawn until teatime.",
            "critical_failure": "One hoovers up the sign and then the doormat.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
    ],
}
