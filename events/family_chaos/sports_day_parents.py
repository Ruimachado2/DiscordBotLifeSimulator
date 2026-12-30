# The Grown-Ups' Sprint

EVENT = {
    "id": "family_parents_race",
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
    "weight": 4,
    "title": "The Grown-Ups' Sprint",
    "description": "It's sports day. {child} looks at you, then at the parents limbering up in running spikes, then back at you.",
    "options": [
        {
            "label": "Run to win",
            "description": "For the family name.",
            "critical_success": "You break the school record and {child} is insufferably proud.",
            "success": "You win by a nose. {child} wears your rosette.",
            "mild_success": "You come third and {child} says it's basically first.",
            "mild_failure": "Your shoe comes off.",
            "failure": "You pull something audible.",
            "critical_failure": "You take down the whole field and the egg-and-spoon table.",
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
                "happiness": "-S",
            },
        },
        {
            "label": "Jog and wave",
            "description": "Enjoy it.",
            "critical_success": "You stop to help a fallen dad and get the biggest cheer of the day.",
            "success": "A cheerful fourth. {child} waves back.",
            "mild_success": "Last but one, smiling.",
            "mild_failure": "Last, and someone's gran passed you.",
            "failure": "You're lapped in a single-length race.",
            "critical_failure": "You wave so hard you run into the head teacher.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Offer to hold the finishing tape",
            "description": "Vital work.",
            "critical_success": "You're invited to be starter for every year to come.",
            "success": "You hold it beautifully.",
            "mild_success": "You hold one end.",
            "mild_failure": "{child} looks disappointed.",
            "failure": "You let go too soon and there's a dispute.",
            "critical_failure": "The tape takes a runner clean off their feet.",
            "effects": {
                "social": "+S",
                "stress": "-S",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Train them instead",
            "description": "Early mornings.",
            "critical_success": "{child} wins three rosettes and thanks you by name.",
            "success": "You both get fitter, and {child} loves it.",
            "mild_success": "You get fitter. {child} watches.",
            "mild_failure": "Neither of you gets up.",
            "failure": "{child} resigns from your training programme.",
            "critical_failure": "You train so hard that neither of you can walk on the day.",
            "effects": {
                "fitness": "+M",
                "social": "+S",
            },
            "checks": {
                "stress": -1,
            },
        },
    ],
}
