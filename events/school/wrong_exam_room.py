# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_school_wrong_exam_room [school/after_school_wrong_exam_room.py]: do_the_spanish_paper_anyway on a loss (in 2 to 8 days)
#   after_school_wrong_exam_room_well [school/after_school_wrong_exam_room_well.py]: do_the_spanish_paper_anyway on a win (in 2 to 8 days)
# --- End of story links ---

# The Wrong Exam Hall

EVENT = {
    "id": "school_wrong_exam_room",
    "stages": ["teen"],
    "title": "The Wrong Exam Hall",
    "description": (
        "You sit down for your exam, open the paper and discover it is about Spanish verbs. You are doing Geography.\n\nFifty other students are writing fast. The teacher watching the exam is eating a very quiet apple."
    ),
    "options": [
        {
            "label": "Put up your hand and own up",
            "conduct": "honest",
            "description": "Honesty. Awkward honesty.",
            "critical_success": "The teacher in charge rushes you to the right hall like a police escort, and you finish with time to spare. You write the best coastal erosion essay of your life.",
            "success": "You are led to the right room with ten minutes to spare. You write fast and feel very alive.",
            "mild_success": "You get to the right hall, a little late, and scribble what you can. It is a decent attempt.",
            "mild_failure": "You are moved but the paper is missing. They find it in a bag of sandwiches.",
            "failure": "The right hall has started without you. You get twenty minutes and one pen.",
            "critical_failure": "You find the right room only for it to be locked. A caretaker is sent to find a key. Nobody knows where it is.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "+S", "intelligence": "+S"},
        },
        {
            "label": "Do the Spanish paper anyway",
            "description": "How hard can it be?",
            "critical_success": "You somehow answer everything in Spanish-sounding English and the marker lets you pass because you were so creative. You can now order a coffee in Madrid.",
            "success": "You recognise a few words from songs and holidays. You fill the paper with great confidence.",
            "mild_success": "You get three questions right. All three were about food.",
            "mild_failure": "You write 'gracias' in every answer. It is a polite paper.",
            "failure": "You fill four pages with confident nonsense. A marker writes 'interesting' next to it.",
            "critical_failure": "Your answers are all about a llama called Pedro. They are circulated in the staff room for years.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "intelligence": "-S"},
        },
        {
            "label": "Draw a map and call it Geography",
            "conduct": "shifty",
            "description": "Fake it. Colour it.",
            "critical_success": "Your hand-drawn map of Spain and Portugal is so lovely that the teacher in charge takes a photo. It earns a certificate and a hello.",
            "success": "You draw Spain in beautiful detail and label it all. A teacher says 'That is a bold approach'.",
            "mild_success": "Your map is a bit lopsided but there are some nice mountains. You keep drawing.",
            "mild_failure": "Spain looks a bit like a boot. You add a sock.",
            "failure": "The map looks like a potato. A labelled potato.",
            "critical_failure": "You accidentally draw your own street in a very bold pen. It is on the front of the paper for ever.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Quietly leave and hide in the toilets",
            "description": "Plan B: avoid everything.",
            "critical_success": "You hide for an hour, work out the whole thing and rejoin the right exam with a bit of fresh air. It is a good plan, and nobody asks.",
            "success": "The toilets are quiet and cool. You take a deep breath and a long look in the mirror.",
            "mild_success": "You hide for a while and come out calmer. Still the wrong exam, but calmer.",
            "mild_failure": "Someone else is hiding in the next cubicle. You both stay silent. A long and awkward hour.",
            "failure": "A teacher finds you and walks you straight back to the wrong exam. The apple is still being eaten.",
            "critical_failure": "The toilets are locked from the outside. You are rescued at lunch by a very surprised cleaner.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "-S"},
        },
        {
            "label": "Check the old answer key",
            "description": "You never did throw it away.",
            "critical_success": "By a miracle it's the key to this very Spanish paper. You get top marks in a subject you don't take.",
            "success": "You find the right room on the back of it, where someone drew a map. You arrive in good time.",
            "mild_success": "The key is for maths, but holding it calms you down.",
            "mild_failure": "It's last year's. So, it turns out, are your answers.",
            "failure": "The teacher in charge stops eating her apple and takes the key off you.",
            "critical_failure": "She recognises the handwriting as the teacher's. There is a very long meeting.",
            "checks": {"intelligence": 1},
            "effects": {"academics": "+S", "stress": "-S"},
            "difficulty": "hard",
            "failure_effects": {"stress": 20, "academics": "-S"},
            "conditions": {
                "happened": [
                    {"event": "answer_key", "option": "use_the_answer_key", "outcome": "win"}
                ]
            },
        },
    ],
}
