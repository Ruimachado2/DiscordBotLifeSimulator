# The Costume Is Due Tomorrow

EVENT = {
    "id": "family_school_play",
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
    "weight": 4,
    "title": "The Costume Is Due Tomorrow",
    "description": "At bedtime {child} mentions that they're playing a lighthouse in the school play. The play is tomorrow.",
    "options": [
        {
            "label": "Sew through the night",
            "description": "With a lamp on your head.",
            "critical_success": "The lighthouse actually flashes. {child} gets a standing ovation and hugs you in public.",
            "success": "A very respectable lighthouse. {child} beams.",
            "mild_success": "It's more of a striped tube, but {child} likes it.",
            "mild_failure": "The lamp falls off in scene one.",
            "failure": "You sew the armholes shut.",
            "critical_failure": "{child} goes on in a traffic cone and won't look at you.",
            "effects": {
                "happiness": "+M",
                "stress": "+M",
            },
            "checks": {
                "intelligence": 1,
                "stress": -1,
            },
        },
        {
            "label": "Ask a neighbour with a sewing machine",
            "description": "Humble yourself.",
            "critical_success": "The neighbour produces a masterpiece and refuses all thanks.",
            "standing": {
                "critical_failure": {
                    "neighbours": "-2",
                },
            },
            "success": "It's done by nine, with biscuits.",
            "mild_success": "It's done, after a long story about hips.",
            "mild_failure": "The neighbour only does curtains.",
            "failure": "You wake the whole house.",
            "critical_failure": "You wake the whole street, who have views.",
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
            "label": "Persuade them to be a rock",
            "description": "Rocks need no sewing.",
            "critical_success": "{child} plays the rock with such feeling that the paper mentions it.",
            "success": "{child} agrees rocks are important.",
            "mild_success": "{child} agrees, suspiciously.",
            "mild_failure": "{child} sees what you're doing.",
            "failure": "There are tears until midnight.",
            "critical_failure": "{child} tells the teacher you 'couldn't be bothered'.",
            "effects": {
                "happiness": "+S",
                "intelligence": "+S",
            },
            "checks": {
                "social": 1,
            },
            "conduct": "shifty",
        },
        {
            "label": "Buy one",
            "description": "Money solves fabric.",
            "critical_success": "The shop has a perfect one, reduced.",
            "success": "Sorted.",
            "mild_success": "It's a bit big.",
            "mild_failure": "It's a windmill.",
            "failure": "It's a lighthouse for a dog.",
            "critical_failure": "The only one left is a pepper pot.",
            "effects": {
                "money": "-S",
                "stress": "-M",
            },
        },
    ],
}
