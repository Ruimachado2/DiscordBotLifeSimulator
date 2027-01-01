# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_use_by_roulette [food_disasters/use_by_roulette.py]: cook_with_it on a loss (in 2 to 8 days)
# May book:
#   then_food_use_by_roulette [food_disasters/then_food_use_by_roulette.py]: study_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows food_use_by_roulette, when "cook_with_it" went badly.

EVENT = {
    "id": "after_food_use_by_roulette",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_use_by_roulette",
        "option": "cook_with_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Pan Lives",
    "description": "You tried **cooking with that old yoghurt** and it went badly. Something in the pan has not given up. It is now bubbling under its lid and has pushed the lid an inch to one side.",
    "options": [
        {
            "label": "Scrub it into oblivion",
            "description": "Gloves on.",
            "critical_success": "The pan comes up like new, and under the last bit you find your reflection smiling.",
            "success": "A hard scrub and the yoghurt era is over.",
            "mild_success": "Mostly gone. The smell has moved into the curtains.",
            "mild_failure": "It fights back with a great deal of froth.",
            "failure": "You feel queasy and have to sit by an open window.",
            "critical_failure": "The scrubbing brush is lost, then the pan, which you have to replace.",
            "effects": {"stress": "-M", "fitness": "+XS"},
            "failure_effects": {"health": -15},
            "checks": {"health": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Study it",
            "description": "This could be science.",
            "critical_success": "It becomes the best sourdough starter in town and people queue for a spoonful.",
            "success": "You make careful notes and a surprisingly nice loaf.",
            "mild_success": "You learn mainly not to lift the lid.",
            "mild_failure": "You learn that it can climb.",
            "failure": "You breathe in at the wrong moment.",
            "critical_failure": "It gets out, and you spend all night chasing it with a colander.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"health": -15},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Put the pan outside",
            "description": "Let nature decide.",
            "critical_success": "A passing chef sniffs it, gasps and pays you for the culture.",
            "success": "By morning the pan is clean and a fox looks very thoughtful.",
            "mild_success": "It is still there, but it is someone else's weather now.",
            "mild_failure": "The neighbours ask, politely, what that is.",
            "failure": "The wind changes and the whole street knows where it came from.",
            "critical_failure": "It crawls next door. There is a meeting about it, and you are the only item.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 15},
            "money_gained": {"critical_success": "+S"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-2"}},
            "critical_failure_effects": {"social": -25},
        },
    ],
}
