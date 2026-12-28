# The Seminar Room Lamp

EVENT = {
    "id": "college_seminar_lamp",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Seminar Room Lamp",
    "description": (
        "In the corner of your seminar room there is a standard lamp that has been switched on "
        "for the whole term. Nobody knows who turned it on. When anyone tries to switch it off, "
        "the tutor says 'oh, leave that'.\n\n"
        "Today the lamp is a slightly warmer colour. Everybody has noticed. Nobody has said so."
    ),
    "options": [
        {
            "label": "Ask the tutor about it",
            "description": "Brave, in a seminar.",
            "critical_success": "The tutor says 'that is an excellent question' and cancels the rest of the seminar to discuss it. You get an A for curiosity.",
            "success": "The tutor gives a long, vague answer that sounds clever. Everybody nods.",
            "mild_success": "The tutor says 'it's a lamp' and looks pleased that you asked.",
            "mild_failure": "The tutor looks at you for a long time and then at the lamp, and then gives you a reading list.",
            "failure": "The tutor goes quiet and asks you to leave 'so the lamp can concentrate'.",
            "critical_failure": "The lamp flickers. The tutor takes off their glasses and says 'now look what you've done'.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+S", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "college_ghost_lecturer"}],
                        "not_happened": [
                            {"event": "college_ghost_lecturer", "option": "skip_his_lectures"}
                        ],
                    },
                    "success": "The tutor lowers their voice and says Professor Ashworth-Pye liked it left on. You nod. You've met. That explains plenty.",
                    "failure": "You mention the dead professor. The tutor goes white and asks you to leave 'so the lamp can concentrate'.",
                },
            ],
        },
        {
            "label": "Write an essay about it",
            "description": "Academic procrastination at its finest.",
            "critical_success": "Your essay on 'The Lamp as Social Contract' is passed round the faculty and one lecturer asks to cite it.",
            "success": "You get a good mark and a note saying 'unexpected, but sound'.",
            "mild_success": "The essay is decent and mostly about shadows.",
            "mild_failure": "You get fifteen hundred words in and realise you have just described a lamp.",
            "failure": "The tutor returns your essay with the single word 'no' and a small drawing of a bulb.",
            "critical_failure": "The essay is flagged as plagiarised, because somebody wrote the same essay in 1983 and signed it 'the lamp'.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+S", "happiness": "+XS"},
        },
        {
            "label": "Sit beside it",
            "description": "It looks cosy.",
            "critical_success": "Sitting by the lamp is the best study session of your life. You absorb two chapters and some warmth.",
            "success": "It is a very comfortable corner. You do good work and feel oddly calm.",
            "mild_success": "You feel faintly watched, but warm.",
            "mild_failure": "You fall asleep, and wake to find everyone has gone and the lamp is turned towards you.",
            "failure": "The lamp is hot and you get a slightly sunburned ear.",
            "critical_failure": "You are told by three different students that the corner is 'taken'. Nobody says by whom.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Switch it off",
            "description": "Somebody has to.",
            "critical_success": "The lamp goes off, the room goes quiet and everyone claps. A strange weight is lifted from the term.",
            "success": "You flick the switch and the room feels lighter. The tutor looks at you, then shrugs, then looks relieved.",
            "mild_success": "The lamp goes off but is back on by the next day. At least you tried.",
            "mild_failure": "The switch is stuck and you spend ten minutes looking like you're stealing a lamp.",
            "failure": "The lamp turns on again as soon as you sit down. Several students gasp.",
            "critical_failure": "The whole room plunges into darkness, including the corridor, and an announcement is made. Your name is on it.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"stress": "-S", "social": "-XS"},
        },
    ],
}
