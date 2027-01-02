# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_roman_delivery_driver [time_travel/roman_delivery_driver.py]: offer_him_tea_and_directions on a win (in 2 to 8 days)
# May book:
#   then_time_roman_delivery_driver [time_travel/then_time_roman_delivery_driver.py]: draw_one_very_good_map on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows time_roman_delivery_driver, when "offer_him_tea_and_directions" went well.

EVENT = {
    "id": "after_time_roman_delivery_driver",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_roman_delivery_driver",
        "option": "offer_him_tea_and_directions",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Roman Recommends You",
    "description": "**You gave the lost Roman delivery driver tea and set him on his way.** He has told the entire depot. There's now a small queue of people in tunics on your step, each holding a parcel.",
    "options": [
        {
            "label": "Run a tea and directions stop",
            "description": "Napkins at the ready.",
            "critical_success": "The drivers adore you and tip in coins that a collector buys for a handsome sum.",
            "success": "A cheerful morning of maps and biscuits. All depart less lost.",
            "mild_success": "Most leave happy, one leaves with your mug.",
            "mild_failure": "You run out of napkins and draw on the wallpaper.",
            "failure": "They all want milk in different centuries.",
            "critical_failure": "They decide your hall is a town square and hold elections in it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Draw one very good map",
            "description": "Teach them to find the way.",
            "critical_success": "Your map is copied onto wax tablets for the whole empire. A mosaic of you arrives.",
            "success": "One map, neatly drawn, and they file off behind the leader.",
            "mild_success": "They follow it, apart from the roundabout.",
            "mild_failure": "They argue over which way up it goes.",
            "failure": "The leader takes it and leaves the others with you.",
            "critical_failure": "Your map sends them all to your neighbour's shed, repeatedly.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Send them next door",
            "description": "Someone else's turn.",
            "critical_success": "The whole street takes one each and has a marvellous time, thanking you for the idea.",
            "success": "They troop off politely. You close the door.",
            "mild_success": "They go, then come back for directions to next door.",
            "mild_failure": "You feel a bit mean as they shuffle off in sandals.",
            "failure": "The neighbours send them straight back with a note.",
            "critical_failure": "Your neighbours see them all leave your house and guess the wrong thing.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "failure": {"neighbours": "-1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
    ],
}
