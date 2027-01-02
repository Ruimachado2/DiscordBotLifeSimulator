# The Science Fair

EVENT = {
    "id": "rel_kid_science_fair",
    "stages": ["adult"],
    "max_age": 54,
    # Not while the baby is still a baby (about 7 days a year at this age).
    "conditions": {
        "children": {"min": 1},
        "not_happened": [
            {
                "event": "rel_baby_question",
                "option": "let_s_have_a_baby",
                "outcome": "win",
                "within_days": 50,
            },
            {"event": "rel_surprise_twins", "within_days": 50},
        ],
    },
    "title": "The Science Fair",
    "description": (
        "{child}'s science fair project is due tomorrow. You find this "
        "out at 9pm.\n\n"
        "Their plan is 'a volcano'. They have a cardboard box, half a "
        "bottle of vinegar and boundless confidence. You have twelve hours."
    ),
    "options": [
        {
            "label": "Build the best volcano ever",
            "description": "Wet paper and glue. Lights. A fog machine.",
            "critical_success": "The volcano erupts on cue, the fog rolls across the hall and the judges invent a new prize just for it. {child} tells everyone you're a genius.",
            "success": "The volcano erupts on cue to gasps from the judges. First prize. {child} thinks you're a genius.",
            "mild_success": "The volcano erupts beautifully, a bit early, onto the judges' shoes. Second prize. {child} is thrilled. The judges are damp.",
            "mild_failure": "The volcano is magnificent but won't erupt. {child} explains it's 'resting'. You get a ribbon just for taking part and a fog machine you can't return.",
            "failure": "The volcano erupts on the bus. The number 12 now smells of vinegar forever.",
            "critical_failure": "The volcano erupts on the bus, in the rush hour, through every window. You make the local news under 'Lava Chaos on the Ring Road'.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "critical_success": "Your degree finally earns its keep. The volcano has a working magma chamber and a footnote. {child} wins the county round.",
                    "success": "You didn't get a degree for nothing. It takes a diagram and an all-nighter, and the volcano erupts on cue. {child} thinks you're a genius.",
                    "mild_failure": "You spend until 4am on the theory and twenty minutes on the volcano.",
                    "failure": "You tell {child} you have a degree, then set up the reaction backwards. The number 12 bus smells of vinegar forever, and they bring up the degree often.",
                }
            ],
            "checks": {"intelligence": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "money": "-S", "stress": "+S"},
            "failure_effects": {"stress": 20, "money": "-S"},
        },
        {
            "label": "Let them do it themselves",
            "description": "It's their project. Supervise only.",
            "critical_success": "Their wobbly volcano wins first prize for 'most original geology'. {child} gives a speech thanking you for staying out of it.",
            "success": "Their wobbly volcano gets a 'most creative' ribbon. They are prouder than you've ever seen them.",
            "mild_success": "Their volcano gets a 'well done' sticker. It's not a prize, but {child} wears it on their jumper all week.",
            "mild_failure": "Their volcano is lovely, but they forgot the vinegar. It sits there quietly. The teacher calls it 'a hill'.",
            "failure": "Their project is a box labelled 'volcano (dormant)'. The teacher gives it a sympathy sticker.",
            "critical_failure": "Their volcano erupts at 2am all over the kitchen ceiling. They hand in a photo of the stain instead. It is not well received.",
            "checks": {"stress": -1, "social": 1},
            "difficulty": "easy",
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Suggest a different project",
            "description": "Volcanoes are done. What about robots?",
            "critical_success": "The robot makes perfect toast, butters it and says 'thank you, judges'. First prize, and a slot on regional television.",
            "success": "Together you build a robot that can (mostly) make toast. It wins a prize and a local news slot.",
            "mild_success": "The robot makes toast, but only burnt toast. The judges award it a ribbon for consistency. {child} is delighted.",
            "mild_failure": "The robot sets off the fire alarm and everyone stands in the car park for an hour. {child} is mildly famous.",
            "failure": "The robot chases the headteacher around the hall. The fair is cancelled. {child} is a legend.",
            "critical_failure": "The robot escapes the hall, makes toast for half the town, and is last seen heading for the motorway. The council writes to you.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Buy a volcano kit online",
            "description": "Next-day delivery. Hopefully.",
            "critical_success": "It arrives at 6am, takes five minutes, and comes with a bonus lava lamp. {child} adds glitter and wins a prize. You go back to bed.",
            "success": "It arrives at 7am. Ten minutes of assembly, and it's actually pretty good.",
            "mild_success": "It arrives at 7am with the instructions in Swedish. The volcano works, but it leans slightly to one side.",
            "mild_failure": "It arrives at 8:55am without the vinegar. {child} hands it in as a 'quiet volcano'.",
            "failure": "The kit arrives three days late. It's a model of a lighthouse.",
            "critical_failure": "It arrives three weeks late. It's a 500-piece model of the Eiffel Tower and a bill for international postage.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "stress": "-M"},
        },
    ],
}
