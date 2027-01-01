# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_lawnmower_loan [alien_abduction/alien_lawnmower_loan.py]: lend_it_the_mower on a win (in 5 to 14 days)
# --- End of story links ---

# Follows a success on lending the mower (alien_lawnmower_loan): their grass had ideas of its own.

EVENT = {
    "id": "alien_lawnmower_grass",
    "title": "The Grass Has Had an Idea",
    "description": "Since the visitor borrowed your mower, something has been growing in the shed. It's their grass. A few seeds must have stuck to the blades. It's now waist high, faintly purple, and it has written 'HELLO AGAIN' across the floor in itself.",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": {
        "event": "alien_lawnmower_loan",
        "outcome": "win",
        "in_days": [5, 14],
        "option": "lend_it_the_mower",
    },
    "options": [
        {
            "label": "Mow it",
            "description": "You know the mower works.",
            "critical_success": "It asks for 'just a trim, short at the sides'. You oblige. It pays you in the best tomatoes you have ever tasted.",
            "success": "You mow it back to a polite stubble. The mower purrs, pleased to be doing alien work again.",
            "mild_success": "You mow most of it. The rest hides behind the paint tins.",
            "mild_failure": "It ducks. You mow the doormat.",
            "failure": "The grass takes the mower off you and mows you, a little.",
            "critical_failure": "The grass calls the visitor, who calls it assault. You pay a fine in a currency that costs a fortune to buy.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "checks": {"health": 1},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Have a chat with it",
            "description": "It did say hello.",
            "critical_success": "It turns out to know your whole lawn personally. By evening you have the finest garden on the street and a weekly gossip.",
            "success": "You chat about rain and drainage. It's surprisingly good company and you learn a lot about soil.",
            "mild_success": "It only knows the one word, but it says it with feeling.",
            "mild_failure": "It asks to see the Moon and sulks when you only have a picture.",
            "failure": "It talks all night. It has four light years of complaints.",
            "critical_failure": "It tells you what your lawn has been saying about you. It is not kind.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Shut the shed and pretend",
            "description": "What grass?",
            "critical_success": "It takes the hint, ties itself into a neat bale and waits by the bins to be collected. Very considerate grass.",
            "success": "You leave it. A week later it has gone, with the good trowel.",
            "mild_success": "You shut the door. A blade waves at you through the keyhole every time you pass.",
            "mild_failure": "It comes out under the door and starts on the path.",
            "failure": "The shed lifts an inch off the ground. You keep not looking.",
            "critical_failure": "The grass takes the shed. You watch it go up the road at a brisk walk.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": -190},
        },
    ],
}
