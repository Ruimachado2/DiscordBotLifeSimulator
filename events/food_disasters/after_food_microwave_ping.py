# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_microwave_ping [food_disasters/microwave_ping.py]: order_a_takeaway on a loss (in 2 to 8 days)
# May book:
#   then_food_microwave_ping [food_disasters/then_food_microwave_ping.py]: learn_to_cook_it_yourself on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_microwave_ping, when "order_a_takeaway" went badly.

EVENT = {
    "id": "after_food_microwave_ping",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_microwave_ping",
        "option": "order_a_takeaway",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Complaint",
    "description": "Your **takeaway to escape the microwave** went wrong. The takeaway has sent a text: 'How did we do? Reply honestly. Our manager reads every word.'",
    "options": [
        {
            "label": "Write a polite complaint",
            "key": "write_a_measured_complaint",
            "description": "Firm but fair.",
            "critical_success": "The manager is so moved by your grammar that a free feast arrives that evening.",
            "success": "You get your money back and a kind note.",
            "mild_success": "You get a voucher for a free naan.",
            "mild_failure": "You get an automatic reply with a smiley face.",
            "failure": "The manager replies at length, disagreeing with every word.",
            "critical_failure": "You send it to the wrong takeaway, who are devastated.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S", "success": "+S"},
        },
        {
            "label": "Say it was lovely",
            "description": "Avoid any fuss.",
            "critical_success": "They are so cheered that the next order is doubled for free.",
            "success": "A polite fib, and everyone moves on.",
            "mild_success": "They send a cheery thank-you and you feel a bit silly.",
            "mild_failure": "They ask you to film a review saying it.",
            "failure": "They send exactly the same meal again, as a treat.",
            "critical_failure": "Your words appear on their window, with your name in large letters.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "shifty",
        },
        {
            "label": "Learn to cook it yourself",
            "description": "No more waiting.",
            "critical_success": "Your homemade version is so good the neighbours ask where you ordered it.",
            "success": "A proper hot dinner, made by you, all the way through.",
            "mild_success": "Edible, hot in places, and yours.",
            "mild_failure": "It takes three hours and tastes of effort.",
            "failure": "You set off the smoke alarm twice.",
            "critical_failure": "You melt a pan and end up eating cereal.",
            "effects": {"intelligence": "+M", "happiness": "+S", "stress": "+S"},
            "failure_effects": {"health": "-S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
