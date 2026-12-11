# The Science Fair

EVENT = {
    "id": "rel_kid_science_fair",
    "stages": ["adult"],
    "max_age": 54,
    "conditions": {"children": {"min": 1}},
    "title": "The Science Fair",
    "description": (
        "Your kid's science fair project is due tomorrow. You find this "
        "out at 9pm.\n\n"
        "Their plan is 'a volcano'. They have a cardboard box, half a "
        "bottle of vinegar and boundless confidence. You have twelve hours."
    ),
    "options": [
        {
            "label": "Build the best volcano ever",
            "description": "Papier-mache. Lights. A fog machine.",
            "success": "The volcano erupts on cue to gasps from the judges. First prize. Your kid thinks you're a genius.",
            "failure": "The volcano erupts in the car. The car now smells of vinegar forever.",
            "checks": {"intelligence": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "money": "-S", "stress": "+S"},
            "failure_effects": {"stress": "+M", "money": "-S"}
        },
        {
            "label": "Let them do it themselves",
            "description": "It's their project. Supervise only.",
            "success": "Their wobbly volcano gets a 'most creative' ribbon. They are prouder than you've ever seen them.",
            "failure": "Their project is a box labelled 'volcano (dormant)'. The teacher gives it a sympathy sticker.",
            "checks": {"stress": -1, "social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-S"}
        },
        {
            "label": "Suggest a different project",
            "description": "Volcanoes are done. What about robots?",
            "success": "Together you build a robot that can (mostly) make toast. It wins a prize and a local news slot.",
            "failure": "The robot chases the headteacher around the hall. The fair is cancelled. Your kid is a legend.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S", "social": "-S"}
        },
        {
            "label": "Buy a volcano kit online",
            "description": "Next-day delivery. Hopefully.",
            "success": "It arrives at 7am. Ten minutes of assembly, and it's actually pretty good.",
            "failure": "The kit arrives three days late. It's a model of a lighthouse.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "stress": "-M"}
        }
    ]
}
