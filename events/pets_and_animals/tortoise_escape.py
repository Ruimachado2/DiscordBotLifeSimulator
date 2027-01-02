# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_rescue_centre [pets_and_animals/rescue_centre.py]: adopt_the_tortoise (in 8 to 25 days)
# --- End of story links ---

# The tortoise from the rescue centre makes another break for it.

EVENT = {
    "id": "pet_tortoise_escape",
    "title": "The Professor Is at Large",
    "description": "The Professor, your tortoise from the rescue centre, is gone. There's a gap under the fence and a single, slow trail through the flowerbed. At his speed he could be as far as next door's recycling.",
    "once": True,
    "conditions": {
        "pets": {
            "min": 1,
        },
    },
    "after": {
        "event": "pet_rescue_centre",
        "option": "adopt_the_tortoise",
        "outcome": ["win", "loss"],
        "in_days": [8, 25],
    },
    "options": [
        {
            "label": "Put up posters",
            "description": "With a photo of his best side.",
            "critical_success": "Half the town joins the search. He's found acting like the boss of a garden centre, and they pay you to let him visit on Saturdays.",
            "success": "A kind stranger rings within the day. He'd got as far as the postbox.",
            "mild_success": "You get nine calls about stones and one about him.",
            "mild_failure": "Someone hands in a different tortoise. You give it back with regret.",
            "failure": "The posters blow away. So does your afternoon.",
            "critical_failure": "The council fine you for putting up posters where you shouldn't, with the Professor watching from under the bench outside.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-M",
            },
            "standing": {"critical_failure": {"council": "-1"}},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Think like a tortoise",
            "description": "Slowly.",
            "critical_success": "You close your eyes, think of lettuce, and walk straight to him. You've rarely felt so wise.",
            "success": "You find him asleep under the rhubarb, exactly where you'd have gone.",
            "mild_success": "It takes all day, mostly because you were being slow.",
            "mild_failure": "You end up lying in the flowerbed. The postman has concerns.",
            "failure": "You think so like a tortoise that you miss tea.",
            "critical_failure": "You fall asleep until spring, or it feels like it.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-M",
                "intelligence": "+S",
            },
        },
        {
            "label": "Wait for him to come back",
            "description": "He knows where the food is.",
            "critical_success": "He's back by nightfall with a lady tortoise, looking very proud.",
            "success": "Three days later he's at the back door, tapping.",
            "mild_success": "He comes back, but only for the lettuce, then leaves again for an hour.",
            "mild_failure": "He returns in autumn and acts as if you're the one who left.",
            "failure": "He sends nothing. You keep putting out salad, which the slugs enjoy.",
            "critical_failure": "He's moved in next door and pretends not to know you until their strawberries run out.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+S",
            },
        },
    ],
}
