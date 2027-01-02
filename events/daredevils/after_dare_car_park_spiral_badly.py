# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_car_park_spiral [daredevils/car_park_spiral.py]: film_someone_else_doing_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_car_park_spiral, when "film_someone_else_doing_it" went badly.

EVENT = {
    "id": "after_dare_car_park_spiral_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_car_park_spiral",
        "option": "film_someone_else_doing_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Car Park's Own Footage",
    "description": "You failed to film that ride down the car park spiral. The attendant says the security camera **caught the whole thing**, and the rider wants you to get hold of it.",
    "options": [
        {
            "label": "Ask him nicely",
            "description": "With a doughnut",
            "critical_success": "He loves films. He adds music to the video and the rider cries with pride.",
            "success": "He hands over a copy and a warning.",
            "mild_success": "He lets you film the screen. It's blurry but it's something.",
            "mild_failure": "He makes you watch eight hours of parked cars.",
            "failure": "He keeps the doughnut and says no.",
            "critical_failure": "He reports the ride, and your name, and there's a fine.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Draw it from memory",
            "description": "A flip book",
            "critical_success": "Your flip book is a huge hit. People pay to flip it.",
            "success": "The rider loves it. It's better than a phone.",
            "mild_success": "The legs are wrong, but you can see what it is.",
            "mild_failure": "It looks like a potato falling downstairs.",
            "failure": "The rider takes it as an insult.",
            "critical_failure": "You draw it on a parked car's dusty window and the owner comes back.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Tell them to forget it",
            "description": "No more spirals",
            "critical_success": "The rider thinks, agrees and takes up something gentle. You're thanked with a pizza.",
            "success": "They sulk briefly and move on.",
            "mild_success": "They agree, muttering.",
            "mild_failure": "They say you owe them a ride-along.",
            "failure": "They tell everyone you're the worst cameraman alive.",
            "critical_failure": "They do it again in daylight and point at you when caught.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": 15, "social": "-S"},
            "conduct": "kind",
        },
    ],
}
