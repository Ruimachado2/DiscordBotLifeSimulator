# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_gravy_flood [food_disasters/gravy_flood.py]: serve_it_as_soup on a win (in 2 to 8 days)
# May book:
#   then_food_gravy_flood [food_disasters/then_food_gravy_flood.py]: sell_the_recipe on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_gravy_flood, when "serve_it_as_soup" went well.

EVENT = {
    "id": "after_food_gravy_flood",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_gravy_flood",
        "option": "serve_it_as_soup",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Soup By Request",
    "description": "You served your flood of gravy **as soup**, and people ate it. Now someone has asked for it again, for the whole street's Sunday supper. They want it exactly the same.",
    "options": [
        {
            "label": "Recreate it faithfully",
            "description": "Flood and all.",
            "critical_success": "You reproduce it perfectly, without using the floor. The street toasts you with spoons.",
            "success": "Everyone has seconds. You are the soup person now.",
            "mild_success": "It is close. People say the first one had more character.",
            "mild_failure": "It comes out thin and nobody can say what is missing.",
            "failure": "You flood the kitchen again, and this time it is lumpy.",
            "critical_failure": "The gravy gets away from you and runs down the street to meet the guests.",
            "effects": {"social": "+M", "happiness": "+M", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "success": {"neighbours": "+1"},
                "critical_success": {"neighbours": "+2"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Sell the recipe",
            "description": "There is money in gravy.",
            "critical_success": "A soup company pays handsomely for 'Floor Gravy', and keeps the name.",
            "success": "A local café buys it and puts it on the menu.",
            "mild_success": "You get a small fee and a free bowl, of your own soup.",
            "mild_failure": "Nobody will buy a recipe that begins with 'spill it'.",
            "failure": "You write it down wrong and have to apologise to a chef.",
            "critical_failure": "The café sends back the recipe, a bill and a very damaged pan.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Confess it came off the floor",
            "description": "They should know.",
            "critical_success": "They already knew, and love you all the more for saying it. Someone brings pudding.",
            "success": "A long pause, then laughter. Honesty wins.",
            "mild_success": "A few people put their spoons down, but kindly.",
            "mild_failure": "Somebody goes a bit green.",
            "failure": "The supper ends early and quickly.",
            "critical_failure": "The news goes round the street and nobody accepts so much as a biscuit from you for a week.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
            "conduct": "honest",
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "critical_failure_effects": {"social": -30},
        },
    ],
}
