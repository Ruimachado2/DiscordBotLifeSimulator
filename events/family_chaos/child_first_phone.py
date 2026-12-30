# The Bedtime Strike

EVENT = {
    "id": "family_bedtime_strike",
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
    "title": "The Bedtime Strike",
    "description": "{child} has declared a strike against bedtime. There's a placard, a list of demands and a biscuit fund.",
    "options": [
        {
            "label": "Negotiate",
            "description": "Meet at the table.",
            "critical_success": "You settle in minutes, and {child} shakes your hand like a statesman.",
            "success": "A fair deal: ten more minutes and one story.",
            "mild_success": "A deal, on their terms.",
            "mild_failure": "Talks collapse over the biscuits.",
            "failure": "You give away the whole weekend.",
            "critical_failure": "You sign something that you'll be bound by until they're grown.",
            "effects": {
                "intelligence": "+S",
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Join the strike",
            "description": "Solidarity.",
            "critical_success": "The best night anyone's had. Nobody sleeps and nobody minds.",
            "success": "A midnight feast and a lot of giggling.",
            "mild_success": "You flag first.",
            "mild_failure": "You fall asleep, and they draw on you.",
            "failure": "Everyone is dreadful in the morning.",
            "critical_failure": "The teacher, the dog next door and the whole street all hear about it.",
            "standing": {
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "effects": {
                "happiness": "+L",
                "stress": "-S",
                "health": "-XS",
            },
            "checks": {
                "happiness": 1,
            },
        },
        {
            "label": "Hold firm",
            "description": "Bed is bed.",
            "critical_success": "{child} is so impressed by your resolve that they go up without a word.",
            "success": "You win, gently.",
            "mild_success": "You win, eventually.",
            "mild_failure": "It lasts until two.",
            "failure": "It lasts all week.",
            "critical_failure": "They bring in the neighbours as observers.",
            "effects": {
                "stress": "+S",
                "health": "+S",
            },
            "checks": {
                "stress": -1,
            },
            "difficulty": "hard",
            "failure_effects": {
                "happiness": "-S",
                "stress": "+M",
            },
        },
        {
            "label": "Read the longest book you own",
            "description": "Wear them down.",
            "critical_success": "Chapter two sends them off, placard in hand, smiling.",
            "success": "The strike ends in snores.",
            "mild_success": "They last till chapter six.",
            "mild_failure": "You drop off first.",
            "failure": "It's a telephone directory and they know.",
            "critical_failure": "They correct your voices until midnight.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "easy",
            "conduct": "kind",
        },
    ],
}
