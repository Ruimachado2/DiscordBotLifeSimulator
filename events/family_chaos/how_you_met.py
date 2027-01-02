# 'How Did You Two Meet?'

EVENT = {
    "id": "family_how_you_met",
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
                "within_days": 84,
            },
            {
                "event": "rel_surprise_twins",
                "within_days": 84,
            },
        ],
        "partner": ["dating", "married"],
    },
    "max_age": 55,
    "weight": 2,
    "title": "'How Did You Two Meet?'",
    "description": "{child} has a school project about how their family began. {partner} is already smiling in a dangerous way.",
    "options": [
        {
            "label": "Tell the true story",
            "description": "Every silly bit.",
            "critical_success": "{child} is delighted, and you and {partner} get very romantic remembering.",
            "success": "A lovely half hour. {child} writes it all down.",
            "mild_success": "You disagree about who spoke first.",
            "mild_failure": "{child} says it's boring.",
            "failure": "{partner} remembers somebody else entirely.",
            "critical_failure": "The true story goes on the classroom wall with a very unflattering drawing.",
            "conduct": "honest",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "social": 1,
            },
        },
        {
            "label": "Invent a pirate rescue",
            "description": "Better material.",
            "critical_success": "The project wins a prize and the local paper wants to meet the pirate.",
            "success": "{child} believes every word.",
            "mild_success": "{child} believes half.",
            "mild_failure": "{child} checks the dates.",
            "failure": "The teacher asks to see the parrot.",
            "critical_failure": "{child} presents it in assembly and is laughed at. You're in real trouble at home.",
            "effects": {
                "happiness": "+M",
                "intelligence": "+M",
            },
            "checks": {
                "intelligence": 1,
            },
            "conduct": "shifty",
            "difficulty": "hard",
        },
        {
            "label": "Get out the photo box",
            "description": "Let the pictures talk.",
            "critical_success": "You find a love note you'd forgotten, and {partner} kisses you.",
            "success": "A cosy evening of bad haircuts.",
            "mild_success": "Mostly pictures of bins.",
            "mild_failure": "The box is under everything.",
            "failure": "The photos have stuck together.",
            "critical_failure": "You find a photo of somebody else you once fancied right at the top.",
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
            "label": "Hand it to {partner}",
            "description": "Their turn.",
            "critical_success": "{partner} tells it so kindly about you that you have to leave the room.",
            "success": "{partner} does a fine job.",
            "mild_success": "{partner} changes a few facts.",
            "mild_failure": "{partner} mentions your trousers.",
            "failure": "{partner} tells the one where you were sick on their shoes.",
            "critical_failure": "The project is titled 'My Family: Nobody Is Quite Sure'.",
            "effects": {
                "stress": "-M",
            },
            "checks": {
                "stress": -1,
            },
        },
    ],
}
