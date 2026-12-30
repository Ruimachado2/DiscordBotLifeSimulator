# The Den

EVENT = {
    "id": "family_den_takeover",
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
    "max_age": 50,
    "weight": 3,
    "title": "The Den",
    "description": "{child} has built a den out of every cushion you own. There is a password, and you don't know it.",
    "options": [
        {
            "label": "Guess the password",
            "description": "Try 'sausages'.",
            "critical_success": "Right first time. You're made Deputy of the Den for life.",
            "success": "You're let in, and spend the best hour of the week on the floor.",
            "mild_success": "You're let in as far as your shoulders.",
            "mild_failure": "Wrong. You may post biscuits through the gap.",
            "failure": "Wrong. The flap closes.",
            "critical_failure": "Your guess is so bad that there's now a sign with your face on it.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Storm the den",
            "description": "No cushion shall stand.",
            "critical_success": "A battle of legend. {child} will still be telling it at their own wedding.",
            "success": "You take the den and everyone ends up in a giggling heap.",
            "mild_success": "A draw, with casualties among the cushions.",
            "mild_failure": "You're repelled by a slipper.",
            "failure": "You put your back out on the pouffe.",
            "critical_failure": "The lamp goes over, then the shelf, then your dignity.",
            "effects": {
                "happiness": "+L",
                "fitness": "+S",
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
            "failure_effects": {
                "health": "-S",
            },
        },
        {
            "label": "Deliver snacks",
            "description": "The key to any fortress.",
            "critical_success": "{child} names the den after you.",
            "success": "A treaty is signed with crumbs.",
            "mild_success": "They take the snacks and shut the flap.",
            "mild_failure": "Wrong biscuits.",
            "failure": "You trip and feed the rug.",
            "critical_failure": "You bring carrot sticks. War is declared.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
            "conduct": "kind",
        },
        {
            "label": "Have a sit down elsewhere",
            "description": "On the floor, apparently.",
            "critical_success": "An entire hour of peace. You almost weep.",
            "success": "A quiet cup of tea.",
            "mild_success": "The floor isn't comfy.",
            "mild_failure": "You're called every two minutes.",
            "failure": "You're conscripted as a sentry.",
            "critical_failure": "The den expands to include you, asleep, with a face drawn on.",
            "effects": {
                "stress": "-M",
            },
            "difficulty": "easy",
        },
    ],
}
