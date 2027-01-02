# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_fridge_civilisation [food_disasters/fridge_civilisation.py]: buy_your_own_mini_fridge on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_fridge_civilisation, when "buy_your_own_mini_fridge" went badly.

EVENT = {
    "id": "after_food_fridge_civilisation",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_fridge_civilisation",
        "option": "buy_your_own_mini_fridge",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
    ],
    "title": "A Delegation of Dairy",
    "description": "Your **mini fridge** did not keep you out of fridge politics. This morning a small pot of cream cheese is waiting by your shoes with a tiny white flag. The big fridge wants talks.",
    "options": [
        {
            "label": "Attend the summit",
            "description": "Kneel on the kitchen floor.",
            "critical_success": "You broker a lasting peace and the coleslaw awards you a medal and some coins it found under the salad drawer.",
            "success": "A truce is signed on a butter wrapper.",
            "mild_success": "A ceasefire until the best-before date.",
            "mild_failure": "The yoghurts walk out.",
            "failure": "You sneeze on the parliament.",
            "critical_failure": "You're held prisoner by the smell and lose the whole morning and your appetite.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Clean everything",
            "description": "Bleach has no politics.",
            "critical_success": "Both fridges sparkle, and under the last tub is a forgotten banknote.",
            "success": "Peace through hygiene.",
            "mild_success": "Mostly clean. A radish survives and remembers.",
            "mild_failure": "The city retreats to the freezer.",
            "failure": "The bleach wins and so does a splitting headache.",
            "critical_failure": "The fridge dies of shock and you have to replace it.",
            "effects": {"health": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": -180},
        },
        {
            "label": "Recognise their nation",
            "description": "Live and let ferment.",
            "critical_success": "They're so grateful they guard your milk with their lives.",
            "success": "They leave your shelf alone from now on.",
            "mild_success": "They agree, but claim the butter.",
            "mild_failure": "They want a seat at your table.",
            "failure": "They tax your sandwiches.",
            "critical_failure": "They take over the bread bin.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "conduct": "kind",
        },
    ],
}
