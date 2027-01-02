# The Box Room

EVENT = {
    "id": "rel_box_room",
    "stages": ["young_adult", "adult"],
    "conditions": {
        "partner": ["dating", "married"],
        "children": {
            "max": 0,
        },
    },
    "max_age": 45,
    "weight": 4,
    "title": "The Box Room",
    "description": "{partner} is standing in the doorway of the box room, holding a paint chart. 'It could be yellow,' they say. 'For somebody small.'",
    "options": [
        {
            "label": "Start painting",
            "description": "Yes. Let's have a baby.",
            "critical_success": "The paint is barely dry when the news comes. Nine months later a sunny, easy baby moves in.",
            "success": "A baby arrives before the year is out, and likes the yellow very much.",
            "mild_success": "A baby arrives, loud and wonderful, and objects to the yellow all night.",
            "mild_failure": "No news yet. The box room stays a very cheerful box room.",
            "failure": "It doesn't happen this time. You put the boxes back.",
            "critical_failure": "You paint yourselves into a corner and argue about names for a baby that isn't coming yet.",
            "sets": {
                "children": "+1",
            },
            "effects": {
                "happiness": "+L",
                "stress": "+M",
            },
            "checks": {
                "happiness": 1,
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Talk about adopting",
            "description": "There's room for someone already here.",
            "critical_success": "The agency says you're the easiest yes of the year, and soon a child is choosing the curtains.",
            "success": "After many forms, a child comes home and claims the box room.",
            "mild_success": "After a mountain of forms and one lost file, a child comes home.",
            "mild_failure": "The agency wants the boxes cleared and six more months.",
            "failure": "The forms come back with coffee on them and you start again.",
            "critical_failure": "The inspector falls over a box, and your file goes to the bottom of the pile.",
            "sets": {
                "children": "+1",
            },
            "conduct": "kind",
            "effects": {
                "happiness": "+L",
                "stress": "+M",
            },
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "difficulty": "hard",
            "failure_effects": {
                "stress": 15,
            },
        },
        {
            "label": "Make it a hobby room",
            "description": "Yellow suits a train set.",
            "critical_success": "The finest hobby room in the county. People visit.",
            "success": "It's a lovely little den.",
            "mild_success": "It's a den with one chair, and you both want it.",
            "mild_failure": "It becomes a box room with a chair.",
            "failure": "You knock the paint tin over on the carpet.",
            "critical_failure": "The shelves come down on the whole collection.",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Ask for more time",
            "description": "The boxes aren't going anywhere.",
            "critical_success": "You talk for hours and feel closer than ever.",
            "success": "{partner} agrees there's no rush.",
            "mild_success": "{partner} keeps the paint chart, just in case.",
            "mild_failure": "{partner} goes quiet.",
            "failure": "{partner} shuts the door a bit hard.",
            "critical_failure": "The paint chart is left on your pillow for a month.",
            "effects": {
                "stress": "-S",
                "happiness": "+XS",
            },
            "checks": {
                "social": 1,
            },
            "conduct": "honest",
        },
    ],
}
