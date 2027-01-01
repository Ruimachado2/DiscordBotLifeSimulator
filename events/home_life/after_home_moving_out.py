# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_moving_out [home_life/moving_out.py]: move_into_the_shed on a win (in 2 to 8 days)
# --- End of story links ---

# Follows home_moving_out, when "move_into_the_shed" went well.

EVENT = {
    "id": "after_home_moving_out",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_moving_out",
        "option": "move_into_the_shed",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"living": "parents"},
    "title": "A Lodger for the Shed",
    "description": "You made a proper home of that shed. So proper that there's a knock at its door at midnight. It's your dad, in slippers, with a flask, asking if he can **stay a few nights**.",
    "options": [
        {
            "label": "Let him stay",
            "description": "There's room for a small one",
            "critical_success": "You have the best talks of your life by fairy light. He slips you some money towards a heater.",
            "success": "A cosy few nights of cards and cocoa.",
            "mild_success": "He's good company, but he snores like a strimmer.",
            "mild_failure": "He rearranges everything by size.",
            "failure": "He brings all his magazines and the radio.",
            "critical_failure": "He knocks over the heater and you both spend the night putting out a beanbag.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Charge him rent",
            "description": "Turnabout is fair play",
            "critical_success": "He pays a month up front and says he's never been prouder of you.",
            "success": "He pays, grumbling in a fond sort of way.",
            "mild_success": "He pays in biscuits and a bit of change.",
            "mild_failure": "He haggles until two in the morning.",
            "failure": "He says he'll take it out of what you owe him for the last few years.",
            "critical_failure": "Your mum hears about it and charges you for the garden.",
            "effects": {"money": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "selfish",
            "money_gained": {"mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Send him back with a plan",
            "description": "Help him make it up with the house",
            "critical_success": "Your advice works a treat. Your mum sends out a whole lasagne by way of thanks.",
            "success": "He goes in, says the right thing and all is calm.",
            "mild_success": "He goes in, but comes back for his flask and stays an hour.",
            "mild_failure": "He practises his apology on you until dawn.",
            "failure": "He gets it wrong and you're now both locked out of the house.",
            "critical_failure": "He tells your mum it was your idea to move in here. She takes back the duvet, the key and the Sunday dinners.",
            "critical_failure_effects": {"happiness": -30},
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
    ],
}
