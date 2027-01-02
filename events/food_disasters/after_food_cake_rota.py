# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_cake_rota [food_disasters/cake_rota.py]: buy_one_and_decant_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_cake_rota, when "buy_one_and_decant_it" went badly.

EVENT = {
    "id": "after_food_cake_rota",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_cake_rota",
        "option": "buy_one_and_decant_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "Bake It Or Else",
    "description": "People found out that the **cake you put on a home plate came from a shop**. Today there's a tin on your doorstep and a typed note from the people who share the baking: 'Say sorry with a sponge. Home-made. We will know.'",
    "options": [
        {
            "label": "Bake it honestly",
            "description": "Flour, eggs, humility.",
            "critical_success": "It's glorious. The note that comes back says 'forgiven', with a gift token tucked inside.",
            "success": "A good sponge, and people respect you again.",
            "mild_success": "It's a bit flat but plainly yours, and that's what counts.",
            "mild_failure": "It sinks in the middle.",
            "failure": "You use salt for sugar.",
            "critical_failure": "The oven smokes, the sponge burns and so does the tin.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Get secret help",
            "description": "A neighbour with a whisk.",
            "critical_success": "Your helper is a genius, nobody suspects and you're declared reformed.",
            "success": "It passes inspection.",
            "mild_success": "It passes, though someone asks how you did the icing.",
            "mild_failure": "Your helper signs the top in icing.",
            "failure": "Your helper tells everyone.",
            "critical_failure": "Your helper sends an invoice, on the plate, where everyone can see.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Reply with a note",
            "description": "'No.'",
            "critical_success": "Your refusal inspires a rebellion, and the whole rota is abolished, to cheers.",
            "success": "They grumble and let it drop.",
            "mild_success": "They let it drop, mostly.",
            "mild_failure": "A second, longer note arrives.",
            "failure": "You're read out in the minutes.",
            "critical_failure": "The minutes are posted through every door in your street.",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
