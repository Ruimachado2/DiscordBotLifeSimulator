# The full conspiracy, on a wall, with string.

EVENT = {
    "id": "cast_reporter_board",
    "title": "The Wall of String",
    "description": (
        "{reporter} the reporter has invited you to his shed. Red string runs from your "
        "school photo to a garden gnome, a supermarket receipt, the moon and a "
        "flapjack.\n\n"
        "'You are the lost heir,' he says. 'The gnomes are your guards. The moon has "
        "been bribed. A tin of flapjacks is the royal seal. Just nod if I'm right.'"
    ),
    "conditions": {"cast": {"reporter": "met"}},
    "weight": 3,
    "options": [
        {
            "label": "Keep your head still",
            "key": "don_t_move_your_head",
            "description": "Not a nod. Not a twitch.",
            "critical_success": "You are a statue. He decides the real heir would have nodded, and takes the string down.",
            "success": "You hold perfectly still. He looks very disappointed.",
            "mild_success": "You only blink twice. He counts it as a maybe.",
            "mild_failure": "A sneeze. 'THAT'S A YES,' he says.",
            "failure": "You nod at a wasp. It is in the paper by teatime.",
            "critical_failure": "You nod off entirely, head bobbing. He fills a whole notebook.",
            "checks": {"health": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"reporter": "-1"}},
            "failure_sets": {"cast": {"reporter": "+1"}},
        },
        {
            "label": "Poke holes in it",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["manor_heir"],
                        "cast": {
                            "reporter": "met",
                        },
                    },
                    "success": "You explain that a great-aunt you'd never heard of did leave you a haunted house, and that's all. He has no answer about the receipt, and much too much interest in the aunt.",
                    "failure": "'Mallowmere Hall,' says {reporter}, and pins a photo of it in the middle of the wall. You've made it far worse.",
                },
            ],
            "description": "The moon can't be bribed.",
            "critical_success": "You take it apart thread by thread. He sits down, very quiet, and says perhaps he should try gardening.",
            "success": "He has no answer about the receipt. That stings him.",
            "mild_success": "You win on the gnome. He still has the moon.",
            "mild_failure": "Every hole you find, he calls 'what they want you to think'.",
            "failure": "Your argument is added to the wall, in green string.",
            "critical_failure": "You correct a detail. 'Only the heir would know that,' he whispers.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 15, "social": "-S"},
            "sets": {"cast": {"reporter": "-2"}},
            "failure_sets": {"cast": {"reporter": "+1"}},
        },
        {
            "label": "Add your own string",
            "text_variants": [
                {
                    "conditions": {
                        "experiences": ["declared_dead"],
                        "cast": {
                            "reporter": "met",
                        },
                    },
                    "success": "You show him where you were officially dead. He sits down. It's the best day of his life.",
                    "failure": "He finds your death certificate. 'HEIR FAKES OWN PASSING,' says the headline.",
                },
            ],
            "description": "You've started, so why not?",
            "critical_success": "Your theory about the lollipop lady is so good that he drops yours and follows that one. You are free of it for an afternoon and very proud.",
            "success": "The two of you have a lovely time. It is mostly about ducks.",
            "mild_success": "You add one bit of string. He adds nine.",
            "mild_failure": "Your string goes to yourself. Oh dear.",
            "failure": "He credits you as 'the heir, finally talking'.",
            "critical_failure": "The string ends up round the whole street. The neighbours are trapped indoors and blame you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-M"},
            "sets": {"cast": {"reporter": "+1"}},
            "failure_sets": {"cast": {"reporter": "+1"}},
            "critical_failure_sets": {"rep": {"neighbours": "-2"}},
        },
    ],
}
