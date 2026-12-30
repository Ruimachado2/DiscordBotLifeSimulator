# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_gravy_flood [food_disasters/gravy_flood.py]: serve_it_as_soup on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_gravy_flood, when "serve_it_as_soup" went badly.

EVENT = {
    "id": "after_food_gravy_flood_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_gravy_flood",
        "option": "serve_it_as_soup",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Don't Bring a Thing",
    "description": "Nobody has forgotten the day you served gravy as soup. Now there's a get-together coming up, and every single guest has rung to say you really, truly, **need not bring anything**.",
    "options": [
        {
            "label": "Bring a dish anyway",
            "description": "Cook something so good it wipes the record.",
            "critical_success": "Your pie is so magnificent that people ask for the recipe and the gravy is forgiven for ever.",
            "success": "It goes down well. Someone even has seconds.",
            "mild_success": "It's eaten, cautiously, from the edges.",
            "mild_failure": "It sits untouched next to a shop-bought quiche.",
            "failure": "The host quietly puts it in the garden.",
            "critical_failure": "It bubbles over in the oven and takes everyone else's food with it.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Bring the napkins",
            "description": "Accept your limits with good grace.",
            "critical_success": "Your napkin swans are the talk of the evening and you're booked for two weddings.",
            "success": "Nice napkins, no casualties.",
            "mild_success": "Nobody notices, which is the idea.",
            "mild_failure": "Someone asks if the napkins are safe to use.",
            "failure": "You bring kitchen roll and it's judged.",
            "critical_failure": "A napkin catches a candle and the tablecloth goes up.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Make the gravy again",
            "description": "Prove that you have mastered it.",
            "critical_success": "Glossy, smooth and exactly one jugful. There's a standing ovation.",
            "success": "It behaves itself perfectly.",
            "mild_success": "A bit thick, but it stays in the jug.",
            "mild_failure": "It's lumpy and someone laughs for too long.",
            "failure": "It starts rising and you have to carry it outside.",
            "critical_failure": "The brown tide returns, and you're buying the host a new rug.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
