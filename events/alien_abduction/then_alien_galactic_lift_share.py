# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_alien_galactic_lift_share [alien_abduction/after_alien_galactic_lift_share.py]: post_them_a_proper_map on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_alien_galactic_lift_share, when "post_them_a_proper_map" went well.

EVENT = {
    "id": "then_alien_galactic_lift_share",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_alien_galactic_lift_share",
        "option": "post_them_a_proper_map",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Commission in Biro",
    "description": "Your **hand-drawn map got the little maroon saucer home**. Now the driver's entire driving club would like maps too, and they've sent a very long roll of paper.",
    "options": [
        {
            "label": "Draw the whole galaxy",
            "description": "Well, the bits you can guess.",
            "critical_success": "It's so handsome they frame it in their clubhouse and send you a crate of glowing fruit.",
            "success": "Your map gets everyone about. A fine thank-you present arrives.",
            "mild_success": "It's good as far as Mars and hopeful after that.",
            "mild_failure": "You run out of blue before the second nebula.",
            "failure": "Half the club ends up at the same moon, complaining.",
            "critical_failure": "You spill tea on it and three saucers circle your house for directions.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Draw a map to the shops",
            "description": "Start with what you know.",
            "critical_success": "They adore the shops. Trade booms, and the grocer gives you a reward for the custom.",
            "success": "A happy club outing for milk.",
            "mild_success": "They find the shops, eventually, from above.",
            "mild_failure": "They land in the bread aisle.",
            "failure": "They come back with someone's trolley.",
            "critical_failure": "They park on your flower bed to ask where the shops are.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Quote them a price",
            "description": "A proper cartographer doesn't work for keyrings.",
            "critical_success": "They pay a king's ransom in coins that are, happily, real.",
            "success": "A fair fee for a few evenings' work.",
            "mild_success": "They offer half and a comet sticker.",
            "mild_failure": "They say the first one was free so why not all of them.",
            "failure": "They buy a map from someone else and get lost.",
            "critical_failure": "The paper bill is enormous and they've gone.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
