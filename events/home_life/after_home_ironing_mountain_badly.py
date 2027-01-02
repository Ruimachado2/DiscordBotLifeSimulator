# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_ironing_mountain [home_life/ironing_mountain.py]: put_it_off_for_another_week on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows home_ironing_mountain, when "put_it_off_for_another_week" went badly.

EVENT = {
    "id": "after_home_ironing_mountain_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_ironing_mountain",
        "option": "put_it_off_for_another_week",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Summit Expedition",
    "description": "You **put the ironing off**, and the mountain has not forgiven you. It now blocks a doorway, and something you actually need today is somewhere near the middle.",
    "options": [
        {
            "label": "Climb into the pile",
            "key": "mount_an_expedition",
            "description": "Rope, snacks, courage",
            "critical_success": "You reach the heart of the mountain and find what you need, plus a banknote from a forgotten pocket.",
            "success": "You dig out the thing you need and fold a fair chunk on the way down.",
            "mild_success": "You find something close enough. It is slightly damp.",
            "mild_failure": "You come back with one sock and a sad feeling.",
            "failure": "An avalanche sends you sliding into the door frame.",
            "critical_failure": "You are buried to the neck and have to shout until someone hears. The thing was in the wash all along.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Iron until it's flat",
            "description": "No more mountains, ever",
            "critical_success": "Four hours later there is only a carpet. You can't stop looking at it.",
            "success": "You clear the lot with the radio on and feel reborn.",
            "mild_success": "You manage half. The half that's left looks smug.",
            "mild_failure": "You iron six things and then iron one of them again by mistake.",
            "failure": "You scorch your favourite top and a finger.",
            "critical_failure": "The iron cord wraps your ankle and the whole board comes down, iron first.",
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"stress": 20, "health": "-XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Wear it crumpled",
            "key": "embrace_the_crumple",
            "description": "Declare it a look",
            "critical_success": "Someone asks where you got the outfit. Crumpled is fashionable now, and you started it.",
            "success": "Nobody notices. You have been freed from the iron for ever.",
            "mild_success": "One person asks if you slept in it. You say yes, with pride.",
            "mild_failure": "Someone offers you a tissue and a sympathetic look.",
            "failure": "You're asked if everything is all right at home, several times, by strangers.",
            "critical_failure": "A kindly passer-by tries to give you coins for a hot meal.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
