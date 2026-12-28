# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   invent_knob_in_the_coat [inventions/knob_in_the_coat.py]: switch_it_off_and_use_a_normal_one on high failure (in 1 to 4 days)
# --- End of story links ---

# The Polite Doorknob

EVENT = {
    "id": "invent_polite_doorknob",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Polite Doorknob",
    "description": (
        "You've fitted your front door with a doorknob that says 'after "
        "you' to anyone who turns it. It is a voice chip, a very small "
        "speaker and a deep sense of etiquette. It has a limited "
        "vocabulary and a strong sense of duty.\n\n"
        "The postman is approaching, and the knob is warming up."
    ),
    "options": [
        {
            "label": "Let the postman test it",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_knob_in_the_coat",
                                "option": "put_it_back_on_the_door",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The knob has been practising since its return. The postman says 'thank you' "
                    "back and goes away smiling.",
                },
                {
                    "conditions": {
                        "flags": [
                            "goose_lodger",
                        ],
                    },
                    "mild_success": "Your lodger answers first, hears 'after you' and takes the parcel in.",
                    "success": "The knob says 'after you' to the postman, and pointedly nothing to the goose.",
                    "failure": "The knob says 'after you' to the goose, who has been waiting for an invitation. So have his friends.",
                },
                {
                    "conditions": {
                        "cast": {
                            "reporter": "met",
                        },
                    },
                    "success": "The postman says 'thank you'. {reporter} the reporter, in a postman's hat, writes down 'royal door'.",
                    "failure": "The postman is {reporter} the reporter in disguise. 'AFTER YOU?' he cries. 'Only royalty gets that!'",
                },
            ],
            "description": "Real-world conditions.",
            "critical_success": "The postman is charmed, tells the whole round and people come to say hello to your door. You get free biscuits for a week.",
            "success": "The postman says 'thank you' back and goes away smiling. The door has made a friend.",
            "mild_success": "The postman looks startled but then laughs. He tips an imaginary hat at your door.",
            "mild_failure": "The knob says 'after you' so many times the postman gets stuck in a loop and leaves the parcel on the step.",
            "failure": "The postman drops a parcel in fright and a small, fragile thing inside makes a worrying noise.",
            "critical_failure": "The postman is so startled he runs off with your letters. You get none for a month and pay to chase them.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Add more phrases",
            "description": "A knob has to say more than one thing.",
            "critical_success": "You teach it 'lovely day' and 'mind the step' and it becomes the star of the street. People knock just to hear it.",
            "success": "The knob gains six phrases and a tiny cough. Guests are delighted.",
            "mild_success": "You add 'cheerio' and it works a treat, except in the rain, when it just mumbles.",
            "mild_failure": "You add 'mind the step' and the knob says it at midnight when you're coming home.",
            "failure": "The new phrases mix up and the knob says 'after step, mind you'. Visitors are baffled.",
            "critical_failure": "The knob learns a rude word from your telly and uses it on a vicar. You get a letter.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "+XS"},
        },
        {
            "label": "Fit one on the bathroom door",
            "description": "A bit of privacy, politely.",
            "critical_success": "The bathroom door says 'occupied, take your time', and your whole household is far calmer. Even the spiders respect it.",
            "success": "It says 'one moment, please' to anyone who tries the handle. Queues go down and the household is calmer.",
            "mild_success": "It works most of the time, apart from the occasional 'after you', which is a bit unfortunate.",
            "mild_failure": "The knob says 'after you' to someone who really did not want to go first. You have a few explaining chats.",
            "failure": "The knob says 'occupied' to everyone all day, so nobody can get in. You are stuck outside with a very full bladder.",
            "critical_failure": "The knob locks in the middle of the night and politely refuses to let you out for two hours. You stay on the floor with a book.",
            "checks": {"health": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Switch it off and use a normal one",
            "description": "Politeness may be overrated.",
            "critical_success": "You are happy, with a plain brass knob and a clean conscience. A very small voice says 'thank you' as you leave. It's the best compliment.",
            "success": "The door is silent and plain and you're relieved. A quiet, normal life resumes.",
            "mild_success": "You fit a plain knob and are glad, but you miss the voice a bit.",
            "mild_failure": "The plain knob sticks, squeaks and falls off. It's worse than the polite one ever was.",
            "failure": "You replace it and find the old knob in your coat pocket, quietly saying 'after you' to your keys.",
            "critical_failure": "The old knob escapes and appears on your neighbour's door. It is more popular than you are.",
            "checks": {"happiness": 1},
            "effects": {"money": "-S", "stress": "-S"},
        },
    ],
}
