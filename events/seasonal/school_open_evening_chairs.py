# The Tiny Chair

EVENT = {
    "id": "season_school_open_evening_chairs",
    "season": "back_to_school",
    "stages": ["adult"],
    "conditions": {"children": {"min": 1}},
    "title": "The Tiny Chair",
    "description": (
        "It's the new term's open evening. The teacher has put out chairs for the grown-ups. "
        "They are the size of shoeboxes, in cheerful colours, and a lot of other parents "
        "have somehow already folded into them.\n\n"
        "You have to sit through twenty minutes of 'learning journeys'."
    ),
    "options": [
        {
            "label": "Fold yourself into the chair",
            "description": "Commit. Knees by ears.",
            "critical_success": "You fit perfectly, which makes the teacher cry with joy. She says you're 'the most engaged parent in a decade' and gives you a gold star sticker.",
            "success": "You make it in with only one small creak. Other parents nod at you with respect.",
            "mild_success": "You're in, but your knees are at your ears. You hear most of the talk, mostly from the left side.",
            "mild_failure": "You're stuck for a minute, then pop out with a noise. A quiet rustle of sympathy goes round the room.",
            "failure": "The chair gives a loud, long crack and you drop to the floor. The teacher gives you a look usually kept for the naughty table.",
            "critical_failure": "You can't get out. Two other parents have to pull you free, and the head teacher takes a photo for the newsletter.",
            "checks": {"fitness": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Stand at the back",
            "description": "Lean on the radiator like a professional.",
            "critical_success": "Standing at the back, you meet the one other sensible parent. You swap numbers and agree to rescue each other from the next meeting.",
            "success": "You hear everything, your back stays happy and the radiator is warm. You feel quietly clever.",
            "mild_success": "You get most of the talk, though you feel a bit like a bouncer.",
            "mild_failure": "The teacher asks you to 'join the circle'. You stay by the wall and nod bravely.",
            "failure": "The radiator is hot. You discover this slowly, then very quickly, in front of everyone.",
            "critical_failure": "You lean on a display of papier-mache planets and Saturn falls on your head in front of the head teacher.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "social": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Ask a bold question",
            "description": "About homework. In a voice.",
            "critical_success": "Your question is so good the teacher says 'finally' and promises to change the homework. The room claps and you're now a legend.",
            "success": "Your point about homework gets a murmur of agreement and a promise that it'll be 'looked at'.",
            "mild_success": "The teacher answers carefully and politely. Nothing changes, but you feel brave.",
            "mild_failure": "Your question gets a long answer about something completely different. You nod to be kind.",
            "failure": "Your question reveals that you've misread the whole timetable. A few parents sigh in a friendly way.",
            "critical_failure": "You ask about a subject that doesn't exist, in confident detail. The teacher writes it down, in case it's a good one.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "stress": "+XS"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "'Ask your council about the roof,' says someone. You ARE the council. You promise a roof and get applause.",
                    "failure": "Somebody recognises you and asks about the car park. You answer questions from a tiny chair for an hour.",
                }
            ],
        },
        {
            "label": "Quietly leave for biscuits",
            "description": "There was a tin by the door.",
            "critical_success": "The biscuits are the good ones. You take two and find a teacher's assistant hiding there, who tells you everything useful in two minutes.",
            "success": "You get a custard cream, a chat with the caretaker and a clear sense of where the school's secrets lie.",
            "mild_success": "A plain biscuit and a chat with the caretaker, who has a lot to say about gutters.",
            "mild_failure": "The tin is empty except for one broken digestive and a note saying 'for staff'.",
            "failure": "You're spotted sneaking out and walked back to your seat by the head teacher, one hand on your shoulder.",
            "critical_failure": "You leave the wrong way and set off the alarm. Open evening finishes with you explaining it to a very tired caretaker.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
