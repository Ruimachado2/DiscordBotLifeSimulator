# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_haunted_toastie [food_disasters/haunted_toastie.py]: put_it_back_in_the_car_boot on a loss (in 2 to 8 days)
# May book:
#   then_food_haunted_toastie [food_disasters/then_food_haunted_toastie.py]: meet_its_demands on a win (in 2 to 8 days)
# --- End of story links ---

# Follows food_haunted_toastie, when "put_it_back_in_the_car_boot" went badly.

EVENT = {
    "id": "after_food_haunted_toastie",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_haunted_toastie",
        "option": "put_it_back_in_the_car_boot",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Toastie Maker Wants Terms",
    "description": "You tried to **get rid of the haunted toastie maker** and it came back. This morning there is a slice of toast by your bed with a list burnt into it. It has headed the list DEMANDS.",
    "options": [
        {
            "label": "Meet its demands",
            "description": "Give it all the cheese it wants.",
            "critical_success": "The toastie maker is delighted and repays you with the finest breakfasts in the county.",
            "success": "A truce. It hums while it works.",
            "mild_success": "It accepts, with a small amendment about pickle.",
            "mild_failure": "The list gets a second slice.",
            "failure": "It wants a brand of cheese that stopped being made before you were born.",
            "critical_failure": "It reads your offer, snaps shut on a tea towel and trips every fuse.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": -90},
        },
        {
            "label": "Take it to an expert",
            "description": "Somebody must know.",
            "critical_success": "An old man at the repair stall whispers to it, and it becomes perfectly, happily ordinary at weekends.",
            "success": "An expert explains it is only lonely. You give it a kettle for company.",
            "mild_success": "The expert shrugs, but sells you a good cloth.",
            "mild_failure": "The expert takes one look and closes the shop.",
            "failure": "The expert is bitten.",
            "critical_failure": "The expert hands it back with an invoice and a bandaged thumb.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Ignore it firmly",
            "description": "It is an appliance.",
            "critical_success": "It sulks, then respects you. From now on it only says THANKS.",
            "success": "It gives up demanding and settles for the odd sandwich.",
            "mild_success": "Neither side gives in. Nobody gets toast.",
            "mild_failure": "It burns IGNORE ME AT YOUR PERIL into every slice.",
            "failure": "It toasts your post.",
            "critical_failure": "It follows you to the shops and shouts crumbs at strangers.",
            "effects": {"stress": "+XS", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
