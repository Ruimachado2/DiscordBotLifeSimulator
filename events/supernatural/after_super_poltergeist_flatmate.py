# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_poltergeist_flatmate [supernatural/poltergeist_flatmate.py]: buy_it_its_own_milk on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows super_poltergeist_flatmate, when "buy_it_its_own_milk" went badly.

EVENT = {
    "id": "after_super_poltergeist_flatmate",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_poltergeist_flatmate",
        "option": "buy_it_its_own_milk",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"living": "shared"},
    "title": "A Letter in Spidery Writing",
    "description": "The poltergeist is still upset about **your gift of milk**. A letter has arrived in spidery writing: 'I HAVE BEEN INSULTED SINCE TUESDAY. YOU MAY APOLOGISE IN THE FORM OF PUDDING.'",
    "options": [
        {
            "label": "Make it a pudding",
            "description": "Trifle heals most things.",
            "critical_success": "The trifle is so fine that it forgives you and leaves a bag of old coins in thanks.",
            "success": "It accepts your crumble with dignity.",
            "mild_success": "It eats the custard and rejects the rest.",
            "mild_failure": "It says this isn't pudding, it's an apology for pudding.",
            "failure": "The pudding hits the ceiling and stays there.",
            "critical_failure": "The oven door slams on your best dish, then every door in the street slams in sympathy.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Write back firmly",
            "description": "You will not be bullied by the deceased.",
            "critical_success": "It's so impressed by your handwriting that it asks to be pen friends.",
            "success": "It replies with one word: 'FAIR.'",
            "mild_success": "It corrects your spelling and lets the matter drop.",
            "mild_failure": "It replies at length. Very great length.",
            "failure": "It hides all your left shoes.",
            "critical_failure": "It photocopies your letter, adds remarks and posts it through every door nearby.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Ignore it",
            "description": "It's dead. It can wait.",
            "critical_success": "It gets bored and takes up knitting. A scarf arrives by way of peace.",
            "success": "Nothing more is heard. You walk about unhaunted.",
            "mild_success": "A tap drips at you, as if telling you off.",
            "mild_failure": "Your tea goes cold the moment you pour it.",
            "failure": "Every light in the house flickers out the word 'RUDE'.",
            "critical_failure": "It shakes the plates off the shelves, one by one, until you give up and eat a pudding.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
