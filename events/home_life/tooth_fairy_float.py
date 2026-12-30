# The Tooth Under the Pillow

EVENT = {
    "id": "family_tooth_night",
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
    "weight": 2,
    "title": "The Tooth Under the Pillow",
    "description": "There's a tooth under {child}'s pillow, a note with terms, and you have no coins at all.",
    "options": [
        {
            "label": "Write an IOU",
            "description": "In very tiny fairy handwriting.",
            "critical_success": "{child} frames it. It's the most prized thing they own.",
            "success": "{child} is enchanted.",
            "mild_success": "{child} accepts it, with a follow-up question.",
            "mild_failure": "The handwriting looks familiar.",
            "failure": "{child} recognises your spelling.",
            "critical_failure": "{child} takes the IOU to school as evidence.",
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Leave something unusual",
            "description": "A nice button.",
            "critical_success": "It's declared a magic button and it goes everywhere.",
            "success": "The button is a success.",
            "mild_success": "The button is acceptable.",
            "mild_failure": "{child} wanted money.",
            "failure": "{child} leaves a complaint under the pillow.",
            "critical_failure": "The button goes up a nose and there's a visit to the nurse.",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
            },
            "checks": {
                "happiness": 1,
            },
            "difficulty": "easy",
        },
        {
            "label": "Search the sofa",
            "description": "There's always something.",
            "critical_success": "You find a fortune in the cushions, more than any fairy ever left.",
            "money_gained": {
                "critical_success": "+S",
            },
            "success": "You find enough and slip it in unseen.",
            "mild_success": "You find one coin and a crisp.",
            "mild_failure": "You find only crisps.",
            "failure": "You wake the household.",
            "critical_failure": "Your arm gets stuck in the sofa until breakfast.",
            "effects": {
                "fitness": "+XS",
                "happiness": "+M",
            },
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Creep in and explain",
            "description": "Tell them the truth, gently.",
            "critical_success": "{child} already knew and was keeping it going for your sake. You both well up.",
            "success": "It's taken very maturely.",
            "mild_success": "It's taken fairly well.",
            "mild_failure": "{child} asks what else isn't real.",
            "failure": "Tears, then a lawyer's tone.",
            "critical_failure": "{child} tells the whole class.",
            "effects": {
                "stress": "-S",
            },
            "conduct": "honest",
            "checks": {
                "social": 1,
            },
        },
    ],
}
