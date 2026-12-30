# The Squash Stall

EVENT = {
    "id": "family_lemonade_stall",
    "stages": ["adult"],
    "conditions": {
        "children": {
            "min": 1,
        },
        "not_happened": [
            {
                "event": "rel_baby_question",
                "option": "let_s_have_a_baby",
                "outcome": "win",
                "within_days": 84,
            },
            {
                "event": "rel_box_room",
                "option": "start_painting",
                "outcome": "win",
                "within_days": 84,
            },
            {
                "event": "rel_baby_shoes",
                "option": "say_yes_to_the_shoes",
                "outcome": "win",
                "within_days": 84,
            },
            {
                "event": "rel_little_blue_line",
                "option": "start_a_list_of_names",
                "outcome": "win",
                "within_days": 84,
            },
            {
                "event": "rel_little_blue_line",
                "option": "tell_the_whole_barbecue",
                "outcome": "win",
                "within_days": 84,
            },
            {
                "event": "rel_little_blue_line",
                "option": "take_it_one_day_at_a_time",
                "outcome": "win",
                "within_days": 84,
            },
            {
                "event": "rel_surprise_twins",
                "within_days": 84,
            },
        ],
    },
    "max_age": 55,
    "weight": 2,
    "title": "The Squash Stall",
    "description": "{child} has opened a squash stall at the gate. The price is five pounds a cup. There have been no customers.",
    "options": [
        {
            "label": "Be the first customer",
            "description": "Pay the full price.",
            "critical_success": "A queue forms behind you and {child} sells out. You're given a share.",
            "money_gained": {
                "critical_success": "+S",
            },
            "success": "{child} is thrilled.",
            "mild_success": "It's very strong squash.",
            "mild_failure": "It's mostly syrup.",
            "failure": "There's a wasp in it.",
            "critical_failure": "You spit it out in front of the only other customer.",
            "conduct": "kind",
            "effects": {
                "happiness": "+M",
                "money": "-XS",
            },
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Teach them about prices",
            "description": "Supply and demand.",
            "critical_success": "{child} cuts the price, adds biscuits and becomes a tycoon by teatime.",
            "success": "A useful lesson.",
            "mild_success": "They lower it to four pounds.",
            "mild_failure": "They put it up to six.",
            "failure": "They charge you for the lesson.",
            "money_lost": {
                "failure": "-XS",
            },
            "critical_failure": "They shut the stall and blame you.",
            "effects": {
                "intelligence": "+M",
                "social": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Drum up trade",
            "description": "Shout in the street.",
            "critical_success": "The whole street turns out and calls it the event of the summer.",
            "success": "Customers arrive.",
            "mild_success": "One customer arrives.",
            "mild_failure": "People cross the road.",
            "failure": "You shout through a window at someone asleep.",
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
            },
            "critical_failure": "A gull answers your call and takes the biscuits.",
            "effects": {
                "social": "+L",
                "stress": "+XS",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Make a bigger sign",
            "description": "Glitter.",
            "critical_success": "The sign is so fine that someone buys it for more than the squash.",
            "money_gained": {
                "critical_success": "+S",
            },
            "success": "A splendid sign.",
            "mild_success": "You spell squash wrong.",
            "mild_failure": "It droops.",
            "failure": "It blows into the road.",
            "critical_failure": "The glitter is in the jug.",
            "effects": {
                "happiness": "+S",
                "intelligence": "+S",
            },
            "checks": {
                "stress": -1,
            },
            "difficulty": "easy",
        },
    ],
}
