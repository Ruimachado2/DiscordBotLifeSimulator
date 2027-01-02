# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_metal_detector [the_park/metal_detector.py]: fetch_the_keeper on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows park_metal_detector, when "fetch_the_keeper" went badly.

EVENT = {
    "id": "after_park_metal_detector_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "park_metal_detector",
        "option": "fetch_the_keeper",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Under Observation",
    "description": "Ever since you fetched him over to the prize flowerbed, **the park keeper has been watching you**. It went badly, and he hasn't forgotten.\n\nToday he's behind a bush, holding a notebook. The bush is smaller than he is.",
    "options": [
        {
            "label": "Offer to weed with him",
            "description": "Win him over the hard way.",
            "critical_success": "You weed so beautifully that he shows you the secret fernery and gives you a cutting nobody else has ever had.",
            "success": "A friendly afternoon together. The notebook goes away.",
            "mild_success": "He lets you do the path, under supervision.",
            "mild_failure": "You pull up the wrong thing.",
            "failure": "You do three hours in the drizzle and he still writes it down.",
            "critical_failure": "You weed the entire prize display. Every plant there was planted on purpose, even the dandelions.",
            "effects": {"fitness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
        },
        {
            "label": "Say hello to the shrub",
            "description": "Very loudly.",
            "critical_success": "He's so startled and then so amused that you end up sharing his sandwiches. A friendship of sorts begins.",
            "success": "He comes out, looking embarrassed, and agrees to stop fighting.",
            "mild_success": "He pretends to be pruning.",
            "mild_failure": "He insists there's nobody there.",
            "failure": "He follows you home at a distance, rustling.",
            "critical_failure": "He's so offended that he bans you from the grass.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Lead him on a long walk",
            "description": "See how keen he is.",
            "critical_success": "You do twelve laps at speed. He gives up, you've never felt fitter, and you find a note in the bandstand with a coin in it.",
            "success": "He tires by the duck pond.",
            "mild_success": "He keeps up, puffing.",
            "mild_failure": "He knows a short cut and is waiting.",
            "failure": "You trip over the very flowerbed in question.",
            "critical_failure": "You lead him through the flowerbed. He has photographs, and there's a fine.",
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"critical_failure": -110},
            "critical_failure_effects": {"social": -20},
        },
    ],
}
