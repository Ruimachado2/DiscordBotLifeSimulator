# The Campaign for a Pet

EVENT = {
    "id": "family_pet_campaign",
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
        "pets": {
            "max": 2,
        },
    },
    "max_age": 55,
    "weight": 2.5,
    "title": "The Campaign for a Pet",
    "description": "{child} has made a chart, a slideshow and a binding promise. The subject is a rabbit.",
    "options": [
        {
            "label": "Say yes",
            "description": "You know who'll clean it.",
            "critical_success": "The rabbit is perfect and {child} really does clean it out, every week, for ever.",
            "success": "A rabbit joins the family and {child} is beside themselves.",
            "mild_success": "A rabbit joins the family and you do the cleaning.",
            "mild_failure": "The rabbit arrives and eats the slideshow cable.",
            "failure": "The rabbit arrives and takes against you personally.",
            "critical_failure": "The rabbit arrives and tunnels under the sofa, which it now owns.",
            "effects": {
                "happiness": "+L",
                "stress": "+S",
                "money": "-S",
            },
            "sets": {
                "pets": "+1",
            },
            "failure_sets": {
                "pets": "+1",
            },
        },
        {
            "label": "Offer a trial hamster made of felt",
            "description": "Practise first.",
            "critical_success": "{child} looks after it so seriously that you feel a bit moved.",
            "success": "It goes down well.",
            "mild_success": "It goes down fairly well.",
            "mild_failure": "{child} is insulted.",
            "failure": "The felt one is flung.",
            "critical_failure": "{child} takes you to a tribunal of soft toys.",
            "effects": {
                "happiness": "+S",
                "intelligence": "+S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Present your own slideshow",
            "description": "Why not.",
            "critical_success": "Your slides are so strong that {child} withdraws and asks for one on volcanoes.",
            "success": "A fair debate, and you win it.",
            "mild_success": "A draw.",
            "mild_failure": "Your slides are in the wrong order.",
            "failure": "{child} finds a flaw.",
            "critical_failure": "Your own slide shows a rabbit so sweet that you cry.",
            "effects": {
                "intelligence": "+M",
                "stress": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
        },
        {
            "label": "Say ask your other grown-up, then hide",
            "description": "Tactical retreat.",
            "critical_success": "You're not found until the matter is forgotten.",
            "success": "An effective hiding place.",
            "mild_success": "They find you but forget why.",
            "mild_failure": "Your feet stick out.",
            "failure": "Everyone finds you.",
            "critical_failure": "You get stuck in the airing cupboard.",
            "effects": {
                "stress": "-M",
            },
            "difficulty": "easy",
            "checks": {
                "fitness": 1,
            },
            "conduct": "shifty",
        },
    ],
}
