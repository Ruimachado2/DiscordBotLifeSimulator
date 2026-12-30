# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_haunted_toastie [food_disasters/haunted_toastie.py]: put_it_back_in_the_car_boot on a win (in 2 to 8 days)
# --- End of story links ---

# Follows food_haunted_toastie, when "put_it_back_in_the_car_boot" went well.

EVENT = {
    "id": "after_food_haunted_toastie_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_haunted_toastie",
        "option": "put_it_back_in_the_car_boot",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "A New Sandwich Stall",
    "description": "You packed the haunted toastie maker off at the car boot sale, and life has been peaceful. Then a new stall appears in town, open only at 3am, with a queue round the block and a sign that says **HUNGRY?**",
    "options": [
        {
            "label": "Join the queue",
            "description": "Find out what they're selling.",
            "critical_success": "The finest toastie of your life, free to a former owner. You float home.",
            "success": "A superb cheese and pickle. No questions asked, none answered.",
            "mild_success": "Good toastie, long wait.",
            "mild_failure": "You queue for an hour and they sell out in front of you.",
            "failure": "The toastie is volcanic and so is your tongue.",
            "critical_failure": "Your toastie has your name burnt into it, and they charge extra for personalising.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Set up a rival stall",
            "description": "Cold sandwiches, sensible hours.",
            "critical_success": "Your egg and cress draws half the queue and you make a tidy sum.",
            "success": "A steady trade among people who like to sleep.",
            "mild_success": "You sell a few and eat the rest.",
            "mild_failure": "Nobody wants a cold sandwich at 3am.",
            "failure": "You fall asleep on the stall and someone helps themselves to the cash tin.",
            "critical_failure": "Your bread is found toasted in the morning, every slice, and you bin the lot.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Cross the road",
            "description": "It is not your problem any more.",
            "critical_success": "You walk on and find a twenty pound note on the pavement, which feels like a thank-you.",
            "success": "You go home, sleep well and think of salad.",
            "mild_success": "You keep walking, though you can smell it.",
            "mild_failure": "You dream of melted cheese all night.",
            "failure": "The queue waves at you as one. It's unsettling.",
            "critical_failure": "A warm toastie is waiting on your doorstep, and you lie awake watching it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
