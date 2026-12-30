# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_food_microwave_ping [food_disasters/after_food_microwave_ping.py]: learn_to_cook_it_yourself on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_food_microwave_ping, when "learn_to_cook_it_yourself" went badly.

EVENT = {
    "id": "then_food_microwave_ping",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_food_microwave_ping",
        "option": "learn_to_cook_it_yourself",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Night School",
    "description": "Your **first try at cooking it yourself** did not go well. A leaflet has arrived for a Wednesday class at the church hall: COOKING FOR PEOPLE WHO HAVE TRIED.",
    "options": [
        {
            "label": "Sign up",
            "description": "Bring an apron and some humility.",
            "critical_success": "You're top of the class within an evening and the teacher sends you home with a hamper.",
            "success": "You make a proper curry and eat it proudly.",
            "mild_success": "You learn to chop. It's a start.",
            "mild_failure": "You're paired with someone even worse.",
            "failure": "Your pan is the one everybody gathers round, for the wrong reasons.",
            "critical_failure": "The class is evacuated and they ask you to pay for the oven gloves.",
            "effects": {"intelligence": "+M", "happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Practise one dish all week",
            "description": "Master a single thing.",
            "critical_success": "By Sunday your dhal is legendary. You could make it with your eyes shut.",
            "success": "One good dinner, reliably yours.",
            "mild_success": "You can make it, as long as nobody talks to you.",
            "mild_failure": "Seven nights of the same thing, not improving.",
            "failure": "The smoke alarm learns your routine and starts early.",
            "critical_failure": "You never want to see a lentil again, and your best pan agrees.",
            "effects": {"intelligence": "+S", "health": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Make peace with cereal",
            "description": "A fine meal in its own way.",
            "critical_success": "You discover a perfect mix of three cereals and feel you have nothing left to prove.",
            "success": "Quick, crunchy and no washing up to speak of.",
            "mild_success": "It's fine. It's fine at dinner too.",
            "mild_failure": "The milk has turned.",
            "failure": "You pour with too much confidence and wear some of it.",
            "critical_failure": "A week of cereal leaves you so weary that toast seems like a distant dream.",
            "effects": {"stress": "-M"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
