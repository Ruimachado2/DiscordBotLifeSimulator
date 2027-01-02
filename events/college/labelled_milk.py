# The Labelled Milk

EVENT = {
    "id": "college_labelled_milk",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Labelled Milk",
    "description": (
        "Someone in your student flat has started labelling their food. It began with the milk, 'DO NOT TOUCH - DAVE', and has spread to a single yoghurt, an onion and what appears to be a banana.\n\nNobody in the flat is called Dave. The labels are getting angrier, and today one ends in three exclamation marks."
    ),
    "options": [
        {
            "label": "Label everything you own",
            "description": "If they can do it, so can you.",
            "critical_success": "Your labels are so funny that the whole flat joins in, and the fridge becomes an art show.",
            "success": "The fridge is now a shared joke, with your name and a smiley on every shelf.",
            "mild_success": "A few labels fall off, but the message is clear.",
            "mild_failure": "You label the fridge itself, and then the oven, and then yourself.",
            "failure": "Someone adds 'NO' to every one of your labels, in a better pen.",
            "critical_failure": "You label something that turns out to be a flatmate's science experiment, and now you are responsible for it.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Hold a polite flat meeting",
            "description": "Nobody likes meetings. This will be the exception.",
            "critical_success": "Dave confesses, apologises, and brings in a lasagne that is clearly labelled 'for sharing'.",
            "success": "The meeting is polite, short and ends with a cleaning list nobody ever needs to look at.",
            "mild_success": "Nothing is decided, but there are biscuits.",
            "mild_failure": "Three people talk at once, and one of them cries about a yoghurt.",
            "failure": "It turns into an argument about whose turn it is to buy toilet roll.",
            "critical_failure": "It runs for two hours, and ends with someone being made to write the notes against their will.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "college_cleaning_rota_war"}]},
                    "success": "The flat has survived the Cleaning Rota War and nobody wants another. The meeting is over in four minutes, with hugs.",
                    "failure": "Within a minute someone brings up the sponge. Everyone from the cleaning rota war takes their old side.",
                },
            ],
        },
        {
            "label": "Drink the milk on purpose",
            "description": "A bold act. Nobody will ever know.",
            "critical_success": "It is the nicest milk you have ever had, and a label appears the next day saying 'well played'.",
            "success": "You drink it, wash the glass and leave no clues.",
            "mild_success": "You feel guilty, but the tea tastes good.",
            "mild_failure": "It was the oat milk. You do not like oat milk, and you now have to live with it.",
            "failure": "There is a hair in the milk. It is not your hair.",
            "critical_failure": "The milk is a week out of date, and your stomach is very upset about it.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_fridge_civilisation",
                                "option": "become_their_god",
                                "outcome": "win",
                            }
                        ],
                        "not_happened": [
                            {
                                "event": "college_yoghurt_embassy",
                                "option": "step_down_as_their_god",
                                "outcome": "win",
                            },
                            {
                                "event": "college_fridge_civilisation",
                                "option": "clean_the_fridge",
                                "outcome": "big_win",
                            },
                            {
                                "event": "college_fridge_civilisation",
                                "option": "eat_the_king",
                                "outcome": "big_win",
                            },
                        ],
                    },
                    "success": "The yoghurts see you do it and say nothing. You have an understanding.",
                    "failure": "Something from the fridge civilisation has been in that milk. It would like a word.",
                },
            ],
        },
        {
            "label": "Leave a label in reply",
            "key": "leave_a_counter_label",
            "description": "'DAVE DOES NOT EXIST' might get his attention.",
            "critical_success": "A very tall man called Dave appears at the door, and the labelling stops at once.",
            "success": "The labels stop, and you both agree to peace in felt tip pen.",
            "mild_success": "The labels slow down, though one appears on the kettle.",
            "mild_failure": "A reply appears: 'DAVE EXISTS'. Underlined twice.",
            "failure": "The label fight is now personal, and you find a small label in your bag.",
            "critical_failure": "Your label is stuck to the cat from the flat next door, and the owner needs a word.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": 20},
        },
        {
            "label": "Put the matter to your yoghurts",
            "description": "They see everything in that fridge.",
            "conditions": {
                "happened": [
                    {
                        "event": "college_fridge_civilisation",
                        "option": "become_their_god",
                        "outcome": "win",
                    }
                ],
                "not_happened": [
                    {
                        "event": "college_yoghurt_embassy",
                        "option": "step_down_as_their_god",
                        "outcome": "win",
                    },
                    {
                        "event": "college_fridge_civilisation",
                        "option": "clean_the_fridge",
                        "outcome": "big_win",
                    },
                    {
                        "event": "college_fridge_civilisation",
                        "option": "eat_the_king",
                        "outcome": "big_win",
                    },
                ],
            },
            "critical_success": "The yoghurts name Dave, produce a diary of every theft and ask only for a blessing. The flat is at peace.",
            "success": "A small pot points to the top shelf. Mystery solved, quietly.",
            "mild_success": "Their evidence is mostly prophecy, but it narrows things down.",
            "mild_failure": "They say Dave is a test of faith.",
            "failure": "They want a sacrifice first. It's your own yoghurt.",
            "critical_failure": "They declare that you are Dave. The flat hears.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
