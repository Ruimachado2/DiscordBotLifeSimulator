# The Fire Drill Register

EVENT = {
    "id": "school_fire_drill_register",
    "stages": ["teen"],
    "title": "The Fire Drill Register",
    "description": (
        "The fire alarm goes off halfway through double maths, and the whole school walks out onto the field. It is raining sideways.\n\nYour form tutor has decided that the register must be taken in full, in alphabetical order, saying every name correctly. Your name starts with Z, so you are last. There is one umbrella, and it belongs to the headteacher."
    ),
    "options": [
        {
            "label": "Shelter under the headteacher's umbrella",
            "description": "Bravely squeeze in beside them.",
            "critical_success": "The headteacher lets you in, and spends the whole drill telling you how promising you are. You are named prefect on the spot.",
            "success": "You squeeze under the umbrella and stay lovely and dry. The headteacher pretends not to notice.",
            "mild_success": "You stand half in, half out. One shoulder is dry, and that's something.",
            "mild_failure": "The umbrella moves away by an inch at a time until you're back in the rain.",
            "failure": "The headteacher asks if you've been invited. You haven't. You are soaked and publicly corrected.",
            "critical_failure": "A gust turns the umbrella inside out and you are on the end of it. You are drenched, and the whole school claps.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "critical_failure_sets": {"flags": ["mood_soggy"]},
        },
        {
            "label": "Answer the register in a silly voice",
            "description": "Everything is better in a silly voice.",
            "critical_success": "Your voice becomes a school legend. For a whole term, other forms call out 'Zzzzz-here!' as a greeting, and they mean it kindly.",
            "success": "Your silly voice cheers everyone up and even the tutor hides a smile in her raincoat.",
            "mild_success": "A few people laugh. Mostly the ones who also want to get out of the rain.",
            "mild_failure": "The tutor asks you to say it again in your normal voice, three times, in front of everyone.",
            "failure": "The tutor marks you absent, just to teach you a lesson. You are officially a ghost.",
            "critical_failure": "You are marked absent, and the school spends forty minutes looking for you in the burning building that isn't burning.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "not_happened": [
                            {
                                "event": "school_sentient_register",
                                "option": "feed_it_to_the_shredder",
                            }
                        ],
                        "happened": [{"event": "school_sentient_register"}],
                    },
                    "success": "The register, carried out under the tutor's coat, recognises you anyway. 'Present,' it sighs. 'Regrettably.'",
                    "mild_success": "The register says it will allow the voice, this once, as it is raining.",
                    "failure": "The register remembers you. 'That,' it says from under the tutor's arm, 'is nobody.' Absent.",
                }
            ],
        },
        {
            "label": "Make a hat from your homework",
            "description": "Sort of waterproof.",
            "critical_success": "Your folded hat is a work of art and keeps you totally dry. The art teacher asks to display it, and the maths homework gets full marks for 'originality'.",
            "success": "The paper hat holds up well enough. Your homework is now sort of damp but you're warm.",
            "mild_success": "The hat lasts about six minutes, and then it turns to mush. You enjoyed those six minutes.",
            "mild_failure": "The hat dissolves and takes your maths homework with it.",
            "failure": "The hat dissolves into a papery mush that sticks to your face. You are now Soggy Z.",
            "critical_failure": "The hat falls apart, the ink on your homework runs, and it leaves a blue beard on your face that doesn't wash off until Thursday.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Sneak back inside",
            "description": "The alarm is probably fake.",
            "critical_success": "You slip into the warm empty canteen and eat a free doughnut. Nobody ever finds out and it is the best doughnut of your life.",
            "success": "You sit inside in the dry for twenty minutes and rejoin the line without anyone noticing.",
            "mild_success": "You make it to the corridor before hearing your name. You dash back out, only a bit wet.",
            "mild_failure": "A teacher spots you and walks you back to the field, telling you off all the way.",
            "failure": "You are caught inside by the caretaker, who's very, very quiet about it. You are put on litter duty.",
            "critical_failure": "The alarm was real, in the sense that the canteen's toaster was on fire. You are rescued by a dinner lady with a ladle.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
