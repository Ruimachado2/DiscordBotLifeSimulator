# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   crisis_car_boot_sale [crisis/car_boot_sale.py]: sell_some_old_bits_and_bobs on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows crisis_car_boot_sale, when "sell_some_old_bits_and_bobs" went badly.

EVENT = {
    "id": "after_crisis_car_boot_sale",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "crisis_car_boot_sale",
        "option": "sell_some_old_bits_and_bobs",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Unsold Table",
    "description": "Your Sunday at the car boot sale went badly. The things you didn't sell are back indoors, and this morning you hear something **ticking inside the box**.",
    "options": [
        {
            "label": "Open the box",
            "description": "Carefully, with a wooden spoon.",
            "critical_success": "It's a carriage clock you'd forgotten, and a dealer pays you a very handsome sum for it.",
            "success": "A nice old clock. It fetches enough for a proper shop.",
            "mild_success": "It's an egg timer, but you sell it to a neighbour for pennies.",
            "mild_failure": "It's a lamp. Lamps shouldn't tick.",
            "failure": "The spoon breaks the only valuable thing in there.",
            "critical_failure": "Something springs out and takes the window with it.",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Try again online",
            "description": "No wind, no rain.",
            "critical_success": "People fight to buy a mug with a chip in it. You're amazed, and your money troubles ease.",
            "success": "A few sales and a few pounds, all from the sofa.",
            "mild_success": "One sale. The postage eats most of it.",
            "mild_failure": "A man offers to swap you a lamp.",
            "failure": "You sell the same thing twice and have to refund them both.",
            "critical_failure": "You accidentally bid for all your own things, and win.",
            "effects": {"money": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Give it to the charity shop",
            "description": "Get rid of it all and relax.",
            "critical_success": "In gratitude they make you a cup of tea and point out a benefit you never knew you could claim. It's paid at once.",
            "success": "A tidy home, and you feel much happier.",
            "mild_success": "They take half and hand back a lamp.",
            "mild_failure": "It won't all go through the door.",
            "failure": "They say no, politely, three shops in a row.",
            "critical_failure": "You come home with more than you took.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
        },
    ],
}
