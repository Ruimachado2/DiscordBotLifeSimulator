# The Supply Teacher's Timetable

EVENT = {
    "id": "school_supply_teacher_swap",
    "stages": ["teen"],
    "title": "The Supply Teacher's Timetable",
    "description": (
        "The supply teacher has misplaced the register, the timetable and, "
        "possibly, her glasses. She asks your class which lesson it is.\n\n"
        "Somebody at the back whispers 'Free Period'. Everybody looks at you "
        "to see whether you'll back it up."
    ),
    "options": [
        {
            "label": "Say it's a free period",
            "description": "She did ask.",
            "critical_success": "She nods, hands out colouring sheets and leaves for a restful cup of tea. Not a single other teacher ever notices.",
            "success": "She believes you, and the class plays cards for an hour while she knits. It is, honestly, the best lesson ever.",
            "mild_success": "She believes you about half. You get forty minutes of peace and a short note about it in your planner.",
            "mild_failure": "She checks your planner, which is a different class entirely. You spend the lesson doing extra reading as a punishment.",
            "failure": "The real teacher walks in halfway through. The cards are confiscated, and you are named as the leader.",
            "critical_failure": "The head walks in, sees the cards and arranges a talk on honesty for the whole school, because of you.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Tell her the real lesson",
            "description": "It's French, and you are fluent in saying so.",
            "critical_success": "She is so grateful that she lets you run the lesson. You teach a perfectly sensible hour and she writes a glowing note to the head.",
            "success": "Lesson found, register found, glasses found on her head. She thanks you twice and gives you a sweet.",
            "mild_success": "French goes ahead, but she only knows how to say 'baguette'. You learn what you can.",
            "mild_failure": "She hears 'French' and starts speaking it. No one understands her. It is not the French you remember.",
            "failure": "Bit of a mix-up: it was German. She makes you stand up to apologise to the class for it.",
            "critical_failure": "You tell her the correct lesson. It is the correct lesson for the wrong week. A great deal of paperwork follows.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "answer_key",
                                "option": "report_it_to_a_teacher",
                                "outcome": ["failure", "mild_failure"],
                            }
                        ]
                    },
                    "success": "She finds the lesson, the register and her glasses, and the class mutters 'of course you did'. She gives you a sweet.",
                    "mild_success": "It's the right answer, and the word 'tell-tale' goes round again, quietly.",
                    "failure": "The class remembers the answer key. Nobody will sit near you until Easter.",
                }
            ],
        },
        {
            "label": "Quietly swap name tags",
            "description": "Just to see if she notices.",
            "critical_success": "She calls you all by the wrong names for the whole lesson, and has to say goodbye to a boy called Priscilla. It is a legend by Friday.",
            "success": "Chaos, but not too much. She reads out the names with great authority and nobody answers to the right one.",
            "mild_success": "A few kids find it funny. She finds it confusing, and the real names are restored by break.",
            "mild_failure": "You swap yourself with the clever one and are asked a hard question. The clever one is delighted by this.",
            "failure": "She suspects nothing, but the real teacher does on Monday and asks you to explain why Priscilla is on the register.",
            "critical_failure": "She sends the wrong child to the head, the wrong child gets the praise, and you get the letter home.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Pretend to be the teacher's helper",
            "description": "Take the register. Take charge.",
            "critical_success": "You run the class for an hour. The head hears and gives you a lanyard. The lanyard says 'Helper', which is what you wanted.",
            "success": "She hands you the register and a sticker chart. You are quietly in charge of everyone and feel like a small god.",
            "mild_success": "She lets you hand out worksheets. You feel a little proud, and nobody else is interested.",
            "mild_failure": "She appoints you register monitor, which is a lot of work and no thanks.",
            "failure": "The class decides you've gone over to the teacher's side. They are loud about it all lesson.",
            "critical_failure": "You are put in charge and then asked to account for a missing stapler. You never find it.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
