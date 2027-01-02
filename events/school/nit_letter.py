# The Nit Letter

EVENT = {
    "id": "school_nit_letter",
    "stages": ["teen"],
    "title": "The Letter About the Nits",
    "description": (
        "A letter comes home in every bag. It begins 'Dear Parents' and ends in "
        "capital letters. Somewhere in the middle it uses the word 'outbreak'.\n\n"
        "By break time, everybody in your year is scratching, whether or not "
        "there is anything to scratch. Someone has started calling it 'the itching'."
    ),
    "options": [
        {
            "label": "Check your own head calmly",
            "description": "With a comb and some proper daylight.",
            "critical_success": "Completely clean. You check three friends too and become the year's most trusted comb.",
            "success": "Nothing. A clean head, and a smug afternoon.",
            "mild_success": "You find one suspicious thing, which turns out to be a bit of glitter.",
            "mild_failure": "You scratch through the whole lesson, and it's definitely psychological.",
            "failure": "You find one. One is enough. Your mum is called.",
            "critical_failure": "You find a family. They have settled in, and some of them seem to have names.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
        {
            "label": "Wear a tight hat all week",
            "description": "Nothing gets in. Nothing gets out.",
            "critical_success": "The hat starts a trend, and by Friday half the year is in beanies, and you are the one who started it.",
            "success": "A warm, safe week, with only a small hat mark on your forehead.",
            "mild_success": "The hat is itchy, but you stay safe.",
            "mild_failure": "A teacher makes you take it off in assembly, and you hold it to your chest like a flag.",
            "failure": "The hat is your dad's, and it has a pom-pom the size of a cat.",
            "critical_failure": "The hat is lost in the canteen, and a dinner lady wears it for a week.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"social": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_fringe_at_midnight",
                                "option": "cut_it_straight",
                                "outcome": "failure",
                            }
                        ]
                    },
                    "success": "You still have the hat from the Great Fringe Incident. It serves twice. A safe, warm week.",
                    "mild_success": "Out comes the fringe hat again. People ask what you've done to your hair this time.",
                    "failure": "It's the fringe hat, and it still doesn't suit you.",
                }
            ],
        },
        {
            "label": "Dramatically refuse to be close to anyone",
            "description": "You sit alone at lunch, far from everyone.",
            "critical_success": "Your lonely table becomes a cool exclusive table, and people queue to ask to join.",
            "success": "You eat in peace, feeling very good about yourself.",
            "mild_success": "People find it odd, but it is quiet.",
            "mild_failure": "You are mistaken for the source of the problem, and two people move.",
            "failure": "A rumour goes round that you started it. You didn't.",
            "critical_failure": "The rumour reaches a teacher, who announces your name over the speakers.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
        {
            "label": "Take the family tea-tree oil approach",
            "description": "Your gran has a bottle of it, and strong views.",
            "critical_success": "You smell like a minty forest, nothing could ever live in your hair, and everyone gives you room.",
            "success": "A bit smelly, but safe. Your gran is very proud.",
            "mild_success": "Your hair is shiny and smells of a pharmacy.",
            "mild_failure": "Your eyes water from nine until lunch.",
            "failure": "You use too much. The class asks you to sit at the back, by the open window.",
            "critical_failure": "You smell so strongly of it that a substitute teacher thinks you are a hazard and sends you to the nurse.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"health": "+XS", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
