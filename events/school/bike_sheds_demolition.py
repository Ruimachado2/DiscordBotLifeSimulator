# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   school_robot_embassy [school/robot_embassy.py]: any option except send_a_polite_card on a win (in 25 to 70 days)
# --- End of story links ---

# Third part of the robot's story: the bike sheds are coming down (school_robot_embassy).

EVENT = {
    "id": "school_bike_sheds_demolition",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": [
        {
            "event": "school_robot_embassy",
            "option": "attend_as_guest_of_honour",
            "outcome": "win",
            "in_days": [25, 70],
        },
        {
            "event": "school_robot_embassy",
            "option": "ask_for_a_trade_deal",
            "outcome": "win",
            "in_days": [25, 70],
        },
    ],
    "title": "They're Knocking Down the Bike Sheds",
    "description": "Your old school wants a car park. The Sovereign Nation of the Bike Sheds does not. A bicycle reflector arrives through your letterbox and flashes a message in Morse code: your robot, its government and its flag have until Friday.",
    "options": [
        {
            "label": "Argue its case to the governors",
            "description": "Somebody has to speak for a nation.",
            "critical_success": "You speak about friendship, photocopying and a science fair. The car park is moved. The governors are in tears.",
            "success": "The sheds are listed as a site of special interest. The robot plays its anthem in full.",
            "mild_success": "The sheds are saved, apart from one end, which becomes a disputed territory.",
            "mild_failure": "The governors say they will 'note your comments' and decide in the spring.",
            "failure": "A governor asks if you are the pupil who caused all this. You are. It does not help.",
            "critical_failure": "You get carried away, declare war on the car park and are escorted off the premises.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "sets": {"rep": {"appliances": "+2"}},
            "failure_effects": {"stress": 15},
            "difficulty": "hard",
            "critical_failure_effects": {"social": -25, "stress": 20},
        },
        {
            "label": "Take the robot in at home",
            "description": "Let it live safely in the shed.",
            "critical_success": "It redesigns your shed, insulates it and pays rent in exact change.",
            "success": "It moves in with its flag and is no bother, except for the anthem.",
            "mild_success": "It moves in. So do its filing cabinets.",
            "mild_failure": "It doesn't think much of your shed and says so, daily.",
            "failure": "It takes over the kitchen on the second night.",
            "critical_failure": "It runs an extension lead to next door's. The bill is yours.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "sets": {"rep": {"appliances": "+1"}},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Send your regards and stay out of it",
            "description": "You've left school.",
            "critical_success": "The robot replies that every nation has its day, and sends you the flag to keep. It's rather lovely.",
            "success": "The sheds come down quietly. A short, dignified beep reaches you from somewhere.",
            "mild_success": "The robot moves to the library and seems happy enough there.",
            "mild_failure": "You feel bad about it for longer than you expected.",
            "failure": "Your kettle refuses to boil in protest.",
            "critical_failure": "The robot's final broadcast is on every screen in town, and it names you.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "critical_failure_sets": {"rep": {"appliances": "-2"}},
            "difficulty": "easy",
        },
    ],
}
