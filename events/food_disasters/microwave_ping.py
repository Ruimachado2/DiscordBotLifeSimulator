# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_food_microwave_ping [food_disasters/after_food_microwave_ping.py]: order_a_takeaway on a loss (in 2 to 8 days)
#   after_food_microwave_ping_well [food_disasters/after_food_microwave_ping_well.py]: order_a_takeaway on a win (in 2 to 8 days)
# --- End of story links ---

# The Microwave Ping

EVENT = {
    "id": "food_microwave_ping",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Microwave Ping",
    "description": (
        "You put leftovers in the microwave and set it for two minutes. "
        "It pings. You open the door. It is cold in the middle and "
        "volcanic around the edge, as is the way of microwaves.\n\n"
        "You have a fork in your hand and a decision to make."
    ),
    "options": [
        {
            "label": "Stir it and go again",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "food_burnt_popcorn"}]},
                    "success": "Since the popcorn you stand guard over every second. Four careful rounds later, dinner is perfect.",
                    "failure": "You watch it like a hawk, the popcorn still on your mind, and stir so nervously that the sauce lands on your top.",
                }
            ],
            "description": "Thirty seconds at a time. Patiently.",
            "critical_success": "The leftovers come out hot all the way through. It tastes better than yesterday. You feel unbeatable.",
            "success": "Four careful rounds later, dinner is perfectly warm.",
            "mild_success": "Mostly hot, with one frozen pea in the middle for character.",
            "mild_failure": "You lose count of the rounds and eat dinner half-warm.",
            "failure": "You stir a bit too hard and a lot of sauce lands on your top.",
            "critical_failure": "You open the door at the wrong moment and a blob of tomato lands on the ceiling, where it stays.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Eat the middle cold",
            "description": "Hot edges, cold middle. A balanced meal.",
            "critical_success": "You discover cold-middle is a texture, and you quite like it.",
            "success": "It is perfectly edible. You tell yourself it is a feature.",
            "mild_success": "You eat the hot bits first and the cold bits sullenly.",
            "mild_failure": "The first bite burns and the second is ice. You cannot trust either.",
            "failure": "You scald your tongue and it tastes of nothing until Friday.",
            "critical_failure": "The cold middle is a lot colder than you thought, and you are not feeling well afterwards.",
            "checks": {"health": 1},
            "effects": {"happiness": "+XS", "stress": "-XS"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Give up and make toast",
            "description": "Toast has never let you down.",
            "critical_success": "The toast is golden, the butter melts at precisely the right speed and you feel safe.",
            "success": "Toast, as expected, is good.",
            "mild_success": "Toast. Slightly overdone. Still toast.",
            "mild_failure": "The toaster eats the bread and you have to rescue it with a wooden spoon.",
            "failure": "Burnt toast. The smoke alarm has opinions.",
            "critical_failure": "The toaster sparks, trips the fuse and takes the kitchen lights with it.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Order a takeaway",
            "description": "The microwave has failed. Time to move on.",
            "critical_success": "The takeaway arrives early, hot and with an extra free naan. You forgive the microwave.",
            "success": "A decent, hot dinner, and you only had to open a door.",
            "mild_success": "The takeaway is fine. The leftovers sit sadly in the microwave.",
            "mild_failure": "They send the wrong order. It is still food.",
            "failure": "Delivery takes ninety minutes and the food arrives cold in the middle.",
            "critical_failure": "The driver gets lost, the food is cold and you are charged for a drink you did not order.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
