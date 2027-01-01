# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_food_pancake_ceiling [food_disasters/after_food_pancake_ceiling.py]: give_guided_tours on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_food_pancake_ceiling, when "give_guided_tours" went well.

EVENT = {
    "id": "then_food_pancake_ceiling",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_food_pancake_ceiling",
        "option": "give_guided_tours",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Feast of the Golden One",
    "description": "Your **guided tour of the ceiling pancake** has not been forgotten. The pilgrims have written to say they are founding an annual Feast, and would like you to choose how it is celebrated.",
    "options": [
        {
            "label": "Declare a pancake supper",
            "description": "Everybody flips one.",
            "critical_success": "Hundreds of pancakes, not one dropped. The pilgrims make you Keeper of the Syrup.",
            "success": "A sticky, joyful evening.",
            "mild_success": "A fine supper, although the lemon runs out early.",
            "mild_failure": "Everyone expects you to do the cooking. All of it.",
            "failure": "Three more pancakes end up on your ceiling.",
            "critical_failure": "The frying fat catches, the Golden One comes unstuck in the heat and lands flat over your face. You are served, with lemon, at your own wake.",
            "effects": {"happiness": "+M", "social": "+M", "stress": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "deadly": "Overdid the frying at a pancake supper",
        },
        {
            "label": "Keep it to a silent hour",
            "description": "One hour of looking up, no talking.",
            "critical_success": "It is the most restful hour you have ever spent. A pilgrim leaves a generous offering in the saucer.",
            "success": "Peaceful, dignified and soon over.",
            "mild_success": "Mostly silent, apart from one stomach.",
            "mild_failure": "Somebody asks if the hour has started yet, every ten minutes.",
            "failure": "Your neck locks halfway through.",
            "critical_failure": "Someone snores so loudly that the pancake is seen to tremble.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "health": -15},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Print souvenir tea towels",
            "description": "Every feast needs merchandise.",
            "critical_success": "They sell out before lunch and there is a waiting list.",
            "success": "A tidy little stall and a tidy little profit.",
            "mild_success": "You sell a few. The likeness is loose.",
            "mild_failure": "The pancake on the towel looks like a flannel.",
            "failure": "The pilgrims say selling its face is not proper.",
            "critical_failure": "The whole batch prints as a blank beige circle and you pay for the lot.",
            "effects": {"money": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": -120},
        },
    ],
}
