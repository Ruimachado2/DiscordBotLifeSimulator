# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   diy_shelf_of_destiny [diy/shelf_of_destiny.py]: give_the_cactus_a_chair on high failure (in 2 to 6 days)
# May book:
#   diy_film_night [diy/film_night.py]: share_the_sofa on a win (in 3 to 9 days)
# --- End of story links ---

# The cactus has moved on from chairs.

EVENT = {
    "id": "diy_cactus_sofa",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Cactus Wants the Sofa",
    "after": {
        "event": "diy_shelf_of_destiny",
        "option": "give_the_cactus_a_chair",
        "outcome": "failure",
        "in_days": [2, 6],
    },
    "description": "Ever since you gave it a chair, the cactus has wanted more. This morning it is on the sofa, in your spot, with the remote leaning against its pot.",
    "options": [
        {
            "label": "Put it back firmly",
            "description": "Oven gloves.",
            "critical_success": "It goes without a fight and grows a flower to say sorry.",
            "success": "Back on the windowsill. Order is restored.",
            "mild_success": "It goes back, but to the chair.",
            "mild_failure": "It stings you through the glove.",
            "failure": "You drop it and spend an hour with the dustpan.",
            "critical_failure": "You sit on it. Again, on the very same cactus.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Share the sofa",
            "conduct": "kind",
            "description": "There's room, if you're careful.",
            "critical_success": "It turns out to be a lovely quiet companion with excellent taste in films.",
            "success": "A friendly evening, with one cushion between you.",
            "mild_success": "It keeps the best end.",
            "mild_failure": "You reach for the crisps without looking.",
            "failure": "It won't watch anything but westerns.",
            "critical_failure": "You fall asleep and lean on it.",
            "effects": {"stress": "-M"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Get it a tiny sofa",
            "description": "A compromise.",
            "critical_success": "Its tiny sofa is so charming that a shop asks you to make more.",
            "success": "It adores the tiny sofa.",
            "mild_success": "It uses the tiny sofa as a footstool.",
            "mild_failure": "It's insulted by the fabric.",
            "failure": "Now it wants a tiny telly.",
            "critical_failure": "It takes the tiny sofa and yours.",
            "effects": {"happiness": "+S", "money": "-XS"},
            "money_gained": {"critical_success": "+M"},
        },
    ],
}
