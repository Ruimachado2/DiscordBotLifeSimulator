# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_hamster_escape [pets_and_animals/hamster_escape.py]: tell_your_brother (in 3 to 10 days)
# --- End of story links ---

# Gerald the hamster's list, for whoever told on him.

EVENT = {
    "id": "pet_hamster_list",
    "title": "On the List",
    "description": "There's a scrap of paper in the hamster cage, facing outwards so you can read it. It says THE LIST. There is one name on it, and it's yours. Underneath, Gerald has drawn a very small thumbs-down. Since the business with the escape plan, he has clearly been busy.",
    "stages": ["teen"],
    "once": True,
    "after": {
        "event": "pet_hamster_escape",
        "option": "tell_your_brother",
        "outcome": ["win", "loss"],
        "in_days": [3, 10],
    },
    "options": [
        {
            "label": "Apologise to Gerald",
            "description": "On your knees, at cage height.",
            "critical_success": "Gerald listens gravely, then crosses your name out so hard he goes through the paper. You're square.",
            "success": "He considers your apology for a long time and draws a line through your name.",
            "mild_success": "He crosses out your first name only. It's a start.",
            "mild_failure": "He turns his back on you and eats a seed, loudly.",
            "failure": "He underlines your name.",
            "critical_failure": "He adds your whole family, including the goldfish you haven't got yet.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "stress": "-M",
            },
        },
        {
            "label": "Bring a sunflower seed",
            "description": "The oldest way to win someone over.",
            "critical_success": "You bring the finest seed in the packet. Gerald weeps, tears up the list and lets you hold him.",
            "success": "The seed goes into his cheek and the list goes into his bedding. Matter closed.",
            "mild_success": "He takes the seed and keeps the list, just in case.",
            "mild_failure": "Wrong sort of seed. He knows.",
            "failure": "He takes the seed and hides your house key in the sawdust.",
            "critical_failure": "He bites the hand that feeds him, literally, then updates the list.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
            },
        },
        {
            "label": "Start your own list",
            "description": "Two can play.",
            "critical_success": "Gerald reads your list, sees that you're as good at this as he is and offers peace in writing.",
            "success": "He sees his name at the top and backs down.",
            "mild_success": "Now neither of you will back down. It's oddly fun.",
            "mild_failure": "Your brother finds your list and asks why his hamster is on it.",
            "failure": "Gerald steals your list and shows it to your mum.",
            "critical_failure": "Gerald's list is longer, neater and has diagrams. You've lost.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
        },
        {
            "label": "Sleep with one eye open",
            "description": "He's three inches tall. Probably fine.",
            "critical_success": "Nothing happens for a week and you catch up on all your homework late at night.",
            "success": "Nothing happens. Gerald seems satisfied that you're worried.",
            "mild_success": "You hear tiny footsteps once. Only once.",
            "mild_failure": "You barely sleep. Gerald sleeps wonderfully.",
            "failure": "You wake up with sawdust in your ear.",
            "critical_failure": "You wake to find one eyebrow missing and a very small pair of scissors on the pillow.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
        },
    ],
}
