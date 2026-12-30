# 'Can't You Just Drive Me?'

EVENT = {
    "id": "family_child_needs_lift",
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
        "experiences": ["-driving"],
    },
    "max_age": 55,
    "weight": 6,
    "title": "'Can't You Just Drive Me?'",
    "description": "It's raining. {child} is holding a violin, a cake and a fish tank, and asks why everyone else's grown-ups can drive.",
    "options": [
        {
            "label": "Learn, once and for all",
            "description": "For {child}.",
            "critical_success": "You pass first time, and {child} makes a card with a car on it.",
            "success": "You pass. The school run will never be the same.",
            "mild_success": "You pass at last, and {child} sits in the back with a crash helmet on.",
            "mild_failure": "You fail, and {child} says it's fine in a small voice.",
            "failure": "You fail on the school road, in view of everyone.",
            "critical_failure": "You fail by nudging the lollipop sign.",
            "sets": {
                "experiences": ["driving"],
            },
            "effects": {
                "happiness": "+L",
                "stress": "+XS",
                "money": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
            "conduct": "kind",
        },
        {
            "label": "Borrow a tandem",
            "description": "Practical-ish.",
            "critical_success": "You arrive dry, early and famous.",
            "success": "It becomes your special thing.",
            "mild_success": "You arrive damp.",
            "mild_failure": "The cake doesn't survive.",
            "failure": "The fish tank doesn't survive. The fish is fine.",
            "critical_failure": "You all go into the ford, violin first.",
            "effects": {
                "fitness": "+M",
                "happiness": "+M",
            },
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "health": "-S",
            },
        },
        {
            "label": "Charm another parent",
            "description": "They have a people carrier.",
            "critical_success": "You're added to a rota that lasts for years.",
            "success": "A lift is arranged.",
            "mild_success": "A lift, with a long chat about parking.",
            "mild_failure": "Their car is full.",
            "failure": "They pretend not to see you.",
            "critical_failure": "You get into a stranger's car by mistake.",
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Walk and sing",
            "description": "Make an adventure of it.",
            "critical_success": "{child} remembers it as one of the best days of their life.",
            "success": "A soggy, cheerful walk.",
            "mild_success": "Mostly soggy.",
            "mild_failure": "No singing.",
            "failure": "{child} does not speak to you until spring.",
            "critical_failure": "The violin fills with water and plays itself all night.",
            "effects": {
                "happiness": "+S",
                "health": "+S",
            },
            "checks": {
                "happiness": 1,
            },
        },
    ],
}
