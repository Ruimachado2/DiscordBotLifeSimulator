# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   play_opening_night [amateur_dramatics/opening_night.py]: go_for_the_lead on a win (in 3 days)
# --- End of story links ---

# Auditions at the Scout Hut

EVENT = {
    "id": "play_auditions",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Auditions at the Scout Hut",
    "description": "The town's amateur theatre group is choosing actors for its next play, a murder mystery with a lot of standing near French windows. The director has a flask and is very strict.",
    "options": [
        {
            "label": "Go for the lead",
            "description": "Detective Inspector or nothing.",
            "critical_success": "The director drops her flask. 'That's them,' she whispers, and the part is yours.",
            "success": "You get the lead. Gerry, who has played it since 1987, takes it badly.",
            "mild_success": "You get the lead, on the condition that you learn to stand still.",
            "mild_failure": "You're cast as the body.",
            "failure": "Your voice goes up an octave and stays there.",
            "critical_failure": "You fall through the French windows, which are the only French windows.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "difficulty": "hard",
        },
        {
            "label": "Ask for a small part",
            "description": "A butler, say.",
            "critical_success": "You say your one line, 'Tea, madam?', so well that they change the ending to be about you.",
            "success": "You're the butler and you're a very good butler.",
            "mild_success": "You're the second butler.",
            "mild_failure": "You're a voice offstage.",
            "failure": "You're put in charge of the curtain rope.",
            "critical_failure": "You're cast as a hatstand, and they mean it.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "social": "+S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Offer to paint scenery",
            "description": "No lines, lots of brown paint.",
            "critical_success": "Your painted library is so convincing that an actor tries to take a book out.",
            "success": "A handsome set, and you only smell slightly of paint.",
            "mild_success": "One wall looks splendid. The other is mainly wall.",
            "mild_failure": "You paint over the only door.",
            "failure": "You step in the tray and walk it across the stage.",
            "critical_failure": "The wet set falls on the director.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
            },
        },
        {
            "label": "Do your school-play speech",
            "description": "You still know every word.",
            "conditions": {
                "happened": [
                    {"event": "school_play", "option": "audition_for_the_lead", "outcome": "win"}
                ]
            },
            "critical_success": "The director asks which drama school you went to. You name your ordinary school, and she gives you the very best part.",
            "success": "It still works. A good part and a warm round of applause.",
            "mild_success": "Most of it comes back. You get a decent part.",
            "mild_failure": "It's a speech for a sixteen-year-old, and they notice.",
            "failure": "You get to the middle and it's gone.",
            "critical_failure": "You do all of it, both parts, while Gerry checks his watch.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
    ],
}
