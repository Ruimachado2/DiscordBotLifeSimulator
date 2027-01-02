# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_roman_delivery_driver [time_travel/roman_delivery_driver.py]: offer_him_tea_and_directions on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows time_roman_delivery_driver, when "offer_him_tea_and_directions" went badly.

EVENT = {
    "id": "after_time_roman_delivery_driver_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_roman_delivery_driver",
        "option": "offer_him_tea_and_directions",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Sorry We Missed You",
    "description": "Your tea with the lost Roman was an awkward affair. Today there's **a wax tablet on your doormat**: 'SORRY WE MISSED YOU,' it says in careful capitals, although you were in all day.\n\nIt says your parcel is 'at a neighbouring forum'.",
    "options": [
        {
            "label": "Go and collect it",
            "description": "Follow the little map.",
            "critical_success": "Behind the bus shelter you find the parcel: a jar of very old coins, addressed to whoever bothered.",
            "success": "It's there. It's a nice bowl.",
            "mild_success": "You find it. It's mostly straw and one olive.",
            "mild_failure": "The map is of somewhere else entirely.",
            "failure": "You walk all afternoon and get rained on.",
            "critical_failure": "You arrive two thousand years after closing and drop into the only hole for miles, which is a Roman drain, and very deep. Your parcel is at the bottom, unopened.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+L"},
            "deadly": "Fell down a Roman drain",
        },
        {
            "label": "Translate the small print",
            "description": "There's Latin on the back.",
            "critical_success": "You work out that you're owed compensation for late delivery, and somehow it gets paid.",
            "success": "You crack it, and feel enormously clever.",
            "mild_success": "You understand the main idea: something about a goat.",
            "mild_failure": "You translate it as 'Do not feed the parcel'.",
            "failure": "You're up all night over one verb.",
            "critical_failure": "You read it aloud and apparently accept a second parcel, with charges.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Leave a note out",
            "description": "'Please leave with the neighbours.'",
            "critical_success": "The neighbours are thrilled to take it in, and you all open it together over wine.",
            "success": "It arrives next door. They only peeped a bit.",
            "mild_success": "It arrives, slightly squashed.",
            "mild_failure": "The neighbours get a tablet of their own and are not happy.",
            "failure": "A large jar of fish sauce is left at the wrong house, and they blame you.",
            "critical_failure": "He delivers it through the neighbours' window.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-2"},
            },
        },
    ],
}
