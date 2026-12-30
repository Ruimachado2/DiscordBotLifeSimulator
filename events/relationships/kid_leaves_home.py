# The School Gate

EVENT = {
    "id": "rel_first_day_nerves",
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
    "max_age": 45,
    "weight": 3,
    "title": "The School Gate",
    "description": "It's a big first morning at a new class. {child} is brave. You are very much not.",
    "options": [
        {
            "label": "Be brave too",
            "description": "Wave and walk away.",
            "critical_success": "{child} runs back for one huge hug and then strides in like a champion.",
            "success": "A wave, a grin and in they go.",
            "mild_success": "You hold it together until the corner.",
            "mild_failure": "You cry before they do.",
            "failure": "You follow them in.",
            "critical_failure": "You set off the school fire alarm while peering through a window.",
            "effects": {
                "stress": "-S",
                "happiness": "+M",
            },
            "checks": {
                "stress": -1,
            },
        },
        {
            "label": "Hide in the hedge and watch",
            "description": "Just for an hour.",
            "critical_success": "You see them make a friend at once, and nobody sees you.",
            "success": "They're having a lovely time.",
            "mild_success": "You see mainly leaves.",
            "mild_failure": "A dinner lady spots you.",
            "failure": "{child} spots you and pretends not to know you.",
            "critical_failure": "The caretaker clips the hedge with you in it.",
            "effects": {
                "happiness": "+S",
                "fitness": "+XS",
            },
            "checks": {
                "fitness": 1,
            },
            "conduct": "shifty",
        },
        {
            "label": "Start a parents' tea morning",
            "description": "Misery loves biscuits.",
            "critical_success": "It becomes a town institution and you're its hero.",
            "standing": {
                "critical_success": {
                    "neighbours": "+1",
                },
            },
            "success": "You make several good friends.",
            "mild_success": "Two people come.",
            "mild_failure": "Nobody comes.",
            "failure": "You're left with sixty biscuits.",
            "critical_failure": "You're put in charge of the raffle for ever.",
            "effects": {
                "social": "+L",
                "money": "-XS",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Pack the perfect lunch",
            "description": "Love in a box.",
            "critical_success": "{child} says it's the best lunch in the class and saves you half a biscuit.",
            "success": "It comes home empty.",
            "mild_success": "The crusts come home.",
            "mild_failure": "It all comes home.",
            "failure": "The yoghurt burst.",
            "critical_failure": "You packed the gravy browning.",
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
