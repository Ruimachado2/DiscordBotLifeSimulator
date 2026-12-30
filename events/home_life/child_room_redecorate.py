# A Room Fit for a Person

EVENT = {
    "id": "home_childs_room",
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
    "title": "A Room Fit for a Person",
    "description": "{child} announces that their room is for a baby and must go. They have drawn the new one. It has a slide.",
    "options": [
        {
            "label": "Build it as drawn",
            "description": "Slide and all.",
            "critical_success": "It's a marvel, and every child in the street wants to visit.",
            "success": "The slide works. {child} is overjoyed.",
            "mild_success": "The slide is very short, but it's a slide.",
            "mild_failure": "The slide faces the wall.",
            "failure": "It collapses.",
            "critical_failure": "You're stuck at the top of it until {child} comes home.",
            "effects": {
                "happiness": "+L",
                "stress": "+S",
                "money": "-M",
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
                "fitness": 1,
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
        {
            "label": "Paint one wall together",
            "description": "Their colour choice.",
            "critical_success": "It's the best afternoon you've had in ages, and the wall is lovely.",
            "success": "A cheerful wall.",
            "mild_success": "A bold wall.",
            "mild_failure": "A lot of paint on the carpet.",
            "failure": "They change their mind halfway.",
            "critical_failure": "Paint ends up on the ceiling, the cushions and you.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "stress": -1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Move the furniture and call it new",
            "description": "Free and crafty.",
            "critical_success": "{child} thinks it's a whole new room and thanks you for a week.",
            "success": "It fools them.",
            "mild_success": "It nearly fools them.",
            "mild_failure": "'That's the same bed.'",
            "failure": "The wardrobe won't move back.",
            "critical_failure": "You trap the door shut with yourself inside.",
            "effects": {
                "intelligence": "+S",
                "stress": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
            "conduct": "shifty",
        },
        {
            "label": "Say when they're older",
            "description": "A classic.",
            "critical_success": "{child} agrees and writes you a contract with a date on it.",
            "success": "They accept, for now.",
            "mild_success": "They accept, grudgingly.",
            "mild_failure": "They sulk at tea.",
            "failure": "They sulk all week.",
            "critical_failure": "They redecorate it themselves in felt tip.",
            "effects": {
                "stress": "-XS",
                "intelligence": "+XS",
            },
            "checks": {
                "social": 1,
            },
        },
    ],
}
