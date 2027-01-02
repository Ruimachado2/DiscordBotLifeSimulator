# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_stubborn_eggs [food_disasters/stubborn_eggs.py]: make_egg_mayonnaise on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_stubborn_eggs, when "make_egg_mayonnaise" went badly.

EVENT = {
    "id": "after_food_stubborn_eggs",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_stubborn_eggs",
        "option": "make_egg_mayonnaise",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Picnic Demands a Rematch",
    "description": "Your **egg mayonnaise** was not the triumph you'd planned. The same picnickers are meeting again, and someone has written your name next to the word 'sandwiches', followed by a question mark.",
    "options": [
        {
            "label": "Redeem the egg",
            "description": "Six more. No shells.",
            "critical_success": "Flawless. People ask for the recipe and someone offers to pay you to make a tray for a party.",
            "success": "Smooth, creamy and crunch-free. All is forgiven.",
            "mild_success": "Good, apart from one suspicious crunch.",
            "mild_failure": "The shells stick to the eggs again.",
            "failure": "You overboil them into green rubber.",
            "critical_failure": "The pan boils dry and you need a new one.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Bring something else",
            "description": "Anything without an egg.",
            "critical_success": "Your sausage rolls are the hit of the summer.",
            "success": "A safe plate of flapjacks, gratefully eaten.",
            "mild_success": "Crisps. Accepted.",
            "mild_failure": "Everyone else brought the same thing.",
            "failure": "You're asked where the eggs are, repeatedly.",
            "critical_failure": "Your alternative is a quiche.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Laugh it off first",
            "description": "Arrive wearing an eggbox hat.",
            "critical_success": "You're so funny about it that the story becomes the best bit of the day.",
            "success": "Everyone laughs with you and the pressure's off.",
            "mild_success": "A few chuckles, and one person who doesn't get it.",
            "mild_failure": "The hat blows away into the dip.",
            "failure": "They didn't remember, and now they do.",
            "critical_failure": "A wasp moves into the hat.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"social": "-XS", "stress": 15},
            "checks": {"social": 1},
            "conduct": "honest",
        },
    ],
}
