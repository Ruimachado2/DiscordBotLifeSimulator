# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rel_dishwasher_doctrine [relationships/dishwasher_doctrine.py]: buy_a_second_tiny_dishwasher on a win (in 2 to 8 days)
# --- End of story links ---

# Follows rel_dishwasher_doctrine, when "buy_a_second_tiny_dishwasher" went well.

EVENT = {
    "id": "after_rel_dishwasher_doctrine",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "rel_dishwasher_doctrine",
        "option": "buy_a_second_tiny_dishwasher",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Big One Has Noticed",
    "description": "Ever since **the tiny dishwasher** ended the plate war, the big one has been making a noise. It isn't a washing noise. It's a sulking noise, and it has left a fork in the middle of the floor.",
    "options": [
        {
            "label": "Give the big one some attention",
            "description": "A descale and some kind words.",
            "critical_success": "It purrs, shines every plate and hands you back an earring you lost ages ago.",
            "success": "It settles down and washes better than ever.",
            "mild_success": "It forgives you, though it keeps one saucer hostage.",
            "mild_failure": "It accepts the descaler and carries on sighing.",
            "failure": "It squirts dishwasher liquid at you.",
            "critical_failure": "It empties itself onto the floor, plate by plate, while looking at you. Somehow.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": -200},
            "standing": {
                "critical_success": {"appliances": "+1"},
                "success": {"appliances": "+1"},
                "failure": {"appliances": "-1"},
            },
        },
        {
            "label": "Let them sort it out",
            "description": "They're adults. Sort of.",
            "critical_success": "By morning the big one has adopted the little one and they're doing the pans as a family.",
            "success": "They reach an arrangement: it does plates, the little one does teaspoons.",
            "mild_success": "There's a tense but workable silence.",
            "mild_failure": "The little one hides in your slipper.",
            "failure": "They both go on strike and you wash up by hand.",
            "critical_failure": "There's a duel at dawn. The kitchen floor doesn't recover.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Show the tiny one off",
            "description": "Invite people round to admire it.",
            "critical_success": "A home magazine photographs it and pays you for the privilege. The big one gets the cover too.",
            "success": "Your guests are enchanted and bring you dirty thimbles.",
            "mild_success": "A few people come. One asks if it does baking trays.",
            "mild_failure": "Your guests look at it, then at you, and leave early.",
            "failure": "The big one floods the hall during the tour.",
            "critical_failure": "Both machines perform at once and your guests go home wet.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
