# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fete_tiger_touch_up [village_fete/tiger_touch_up.py]: paint_him_a_magnificent_tiger on a win (in 2 to 6 days)
# --- End of story links ---

# Face Painting Gone Official

EVENT = {
    "id": "fete_face_painting",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Face Painting Gone Official",
    "description": "The face painter has gone to lunch and left a sign, a tray of paints and you in charge. The first customer is a very serious man who wants to be a tiger.",
    "options": [
        {
            "label": "Paint him a magnificent tiger",
            "description": "Orange, black and lots of confidence.",
            "critical_success": "He looks in the mirror, roars, and hands you a generous tip with tears in his eyes.",
            "success": "A very good tiger. He walks off happy.",
            "mild_success": "He looks more like an orange house cat, but he's happy.",
            "mild_failure": "He comes out looking like a very creased bee.",
            "failure": "The black paint runs. He looks covered in soot, and he has a meeting at three.",
            "critical_failure": "You used the shiny house paint left over from fixing the gazebo. He will be a tiger until Easter.",
            "effects": {"happiness": "+S", "social": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Practise on yourself first",
            "description": "Safety first.",
            "critical_success": "Your self-portrait butterfly is so good that a queue forms round the field.",
            "success": "You look splendid, and business picks up.",
            "mild_success": "Your whiskers are uneven, but you look confident, and that helps a lot.",
            "mild_failure": "You get blue in your eye and serve the man blind.",
            "failure": "You can't get it off, and have to go to the shops as a zebra.",
            "critical_failure": "You're allergic. Your face swells up like a balloon animal, no paint needed.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "checks": {"happiness": 1},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Explain you only do stars",
            "description": "Don't promise too much.",
            "critical_success": "Your single star is so perfect he wears it to work all week.",
            "success": "He accepts a star and seems quietly delighted.",
            "mild_success": "He accepts a star, but insists it be a fierce one.",
            "mild_failure": "He sighs and goes to find the real painter.",
            "failure": "Your star has seven and a half points. He counts them aloud.",
            "critical_failure": "He complains to the committee that the sign promised him a tiger. You did not write the sign.",
            "effects": {"stress": "-S", "social": "+XS"},
            "checks": {"social": 1},
            "difficulty": "easy",
        },
    ],
}
