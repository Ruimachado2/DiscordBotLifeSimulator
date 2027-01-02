# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_food_gravy_flood [food_disasters/after_food_gravy_flood.py]: sell_the_recipe on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_food_gravy_flood, when "sell_the_recipe" went badly.

EVENT = {
    "id": "then_food_gravy_flood",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_food_gravy_flood",
        "option": "sell_the_recipe",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Chef at the Door",
    "description": "Trying to **sell the recipe for Floor Gravy** went badly. Now there's a chef on your doorstep, in full white uniform, arms folded. 'I want to see it made,' she says, 'before anybody else in this town believes it.'",
    "options": [
        {
            "label": "Cook it for her",
            "description": "Spill, scoop, serve.",
            "critical_success": "She tastes it, sits down and cries. She books you to cook at her supper club for a fat fee.",
            "success": "She has two bowls and admits there is something in it.",
            "mild_success": "She finishes the bowl and calls it 'brave'.",
            "mild_failure": "She watches you spill it and starts writing.",
            "failure": "Your floor lets you down and it tastes of floor cleaner.",
            "critical_failure": "The pan goes over her shoes, and new shoes for a chef are not cheap.",
            "effects": {"happiness": "+M", "intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": -140},
        },
        {
            "label": "Admit it was a fluke",
            "description": "Some things only happen once.",
            "critical_success": "She confesses her best dish was an accident too, and you swap stories until supper.",
            "success": "She nods. Cooks understand flukes.",
            "mild_success": "She believes you, and looks a little let down.",
            "mild_failure": "She thinks you're hiding the secret and says she'll be back.",
            "failure": "She lectures you on kitchen standards, with gestures.",
            "critical_failure": "She tells the whole market that you are a gravy fraud.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "honest",
        },
        {
            "label": "Ask her for a lesson",
            "description": "Learn to do it on purpose.",
            "critical_success": "By evening you can make a gravy so good that it needs no floor at all.",
            "success": "A patient lesson. Your gravy is now thick and reliable.",
            "mild_success": "You learn one good thing, about onions.",
            "mild_failure": "She gives up when you reach the butter and flour paste.",
            "failure": "You stir when she says wait and wait when she says stir.",
            "critical_failure": "She leaves without her whisk and with a very low opinion of you.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
