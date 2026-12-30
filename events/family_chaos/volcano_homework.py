# The Homework Volcano

EVENT = {
    "id": "family_volcano_homework",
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
    "weight": 3,
    "title": "The Homework Volcano",
    "description": "{child} has to build a volcano. You've been told you may 'help a little'. You already have your sleeves rolled up.",
    "options": [
        {
            "label": "Help a little",
            "description": "Hands behind your back.",
            "critical_success": "{child} builds a marvel all by themselves and wins the class rosette.",
            "success": "A good, honest, wobbly volcano. {child} is proud.",
            "mild_success": "It erupts sideways, but it erupts.",
            "mild_failure": "You can't help yourself and add a tree.",
            "failure": "You take over and {child} goes to watch television.",
            "critical_failure": "You sit on it.",
            "conduct": "honest",
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "checks": {
                "stress": -1,
            },
        },
        {
            "label": "Go absolutely enormous",
            "description": "The kitchen table is the island.",
            "critical_success": "The head teacher moves it to the front hall permanently.",
            "success": "The best volcano in living memory. {child} takes all the credit.",
            "mild_success": "It won't fit through the classroom door, but it's admired from the corridor.",
            "mild_failure": "It never goes off.",
            "failure": "It goes off in the car park early.",
            "critical_failure": "The school is evacuated, and {child} is delighted.",
            "effects": {
                "happiness": "+L",
                "stress": "+S",
                "money": "-XS",
            },
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Use a real recipe",
            "description": "Read the science.",
            "critical_success": "{child} explains magma so well that the teacher takes notes.",
            "success": "You both learn something.",
            "mild_success": "You learn that vinegar is strong.",
            "mild_failure": "You learn nothing.",
            "failure": "The ceiling learns something.",
            "critical_failure": "The recipe was for a sponge. You have a sponge volcano.",
            "effects": {
                "intelligence": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Let dough do the talking",
            "description": "Salt dough and hope.",
            "critical_success": "It's so lovely that {child} keeps it on a shelf for ever.",
            "success": "Simple and sweet.",
            "mild_success": "It's a mound.",
            "mild_failure": "It's still soft in the morning.",
            "failure": "{child} eats some and regrets it.",
            "critical_failure": "It falls off the table onto your foot.",
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
