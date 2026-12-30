# One Whole Evening

EVENT = {
    "id": "rel_nan_minds_the_kids",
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
        "partner": ["dating", "married"],
    },
    "max_age": 50,
    "weight": 3,
    "title": "One Whole Evening",
    "description": "Mum has taken {child} for the night. You and {partner} look at each other across a silent house.",
    "options": [
        {
            "label": "Go out, properly",
            "description": "Remember shoes?",
            "critical_success": "You dance till late and fall in love all over again.",
            "success": "A wonderful night.",
            "mild_success": "A nice night, spent mostly talking about {child}.",
            "mild_failure": "You're both asleep before the starter.",
            "failure": "The restaurant has lost your booking.",
            "critical_failure": "You're rung at nine because of an incident with a marble, and it's up your mum's nose.",
            "effects": {
                "happiness": "+L",
                "social": "+M",
                "money": "-S",
            },
            "checks": {
                "happiness": 1,
            },
        },
        {
            "label": "Go to bed at seven",
            "description": "The wildest option.",
            "critical_success": "Twelve whole hours. You wake up as new people.",
            "success": "Glorious sleep.",
            "mild_success": "A decent sleep.",
            "mild_failure": "You lie awake listening for nobody.",
            "failure": "The smoke alarm chirps till dawn.",
            "critical_failure": "You wake at five out of habit and cannot stop.",
            "effects": {
                "health": "+M",
                "stress": "-L",
            },
            "difficulty": "easy",
        },
        {
            "label": "Clean the whole house",
            "description": "While you can.",
            "critical_success": "It's immaculate, and you find your wedding-day good mood under the sofa.",
            "success": "Spotless.",
            "mild_success": "One room done.",
            "mild_failure": "You find things you can't unsee.",
            "failure": "You start a cupboard and can't finish it.",
            "critical_failure": "You flood the kitchen.",
            "effects": {
                "stress": "-S",
                "intelligence": "+XS",
                "fitness": "+S",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Start an argument you've been saving",
            "description": "No witnesses.",
            "critical_success": "It's over in ten minutes, you both win and there's cake after.",
            "success": "The air is cleared.",
            "mild_success": "It half clears the air.",
            "mild_failure": "It goes round in circles.",
            "failure": "You're still at it at midnight.",
            "critical_failure": "You argue so loudly that the neighbours knock.",
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "effects": {
                "social": "+S",
                "stress": "+XS",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "conduct": "honest",
        },
    ],
}
