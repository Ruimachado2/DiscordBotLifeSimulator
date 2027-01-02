# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_eye_chart [waiting_rooms/eye_chart.py]: read_what_you_see on a loss (in 2 to 8 days)
# May book:
#   then_wait_eye_chart [waiting_rooms/then_wait_eye_chart.py]: cheat_with_a_smuggled_note on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows wait_eye_chart, when "read_what_you_see" went badly.

EVENT = {
    "id": "after_wait_eye_chart",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "wait_eye_chart",
        "option": "read_what_you_see",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Optician Calls You Back",
    "description": "**Your reading of the eye chart went spectacularly wrong**, and the optician has not slept since. You've been called back for a second test, with a bigger chart.",
    "options": [
        {
            "label": "Take the test seriously",
            "description": "Both eyes.",
            "critical_success": "You read every line, including the printer's name. She gives you the glasses free, out of relief.",
            "success": "A careful test, weak glasses and a clear view of the world.",
            "mild_success": "You need glasses for one eye and patience for the other.",
            "mild_failure": "Every time she asks which lens is better, you say 'the first one'.",
            "failure": "You read her name badge as 'Norman'. It isn't.",
            "critical_failure": "The big chart is behind you the whole time.",
            "effects": {"health": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"health": 1},
        },
        {
            "label": "Cheat with a smuggled note",
            "description": "Just a few letters.",
            "critical_success": "Your note is perfect and she says you're a medical wonder.",
            "success": "You only just pass.",
            "mild_success": "You read the note, including 'milk, bread'.",
            "mild_failure": "You can't read the note either.",
            "failure": "She confiscates it and reads it aloud.",
            "critical_failure": "You're now given glasses that are deeply embarrassing to wear.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
        },
        {
            "label": "Ask about the chart",
            "description": "Who wrote that bottom line?",
            "critical_success": "She tells you it was her own little cry for a holiday, and you talk her into one. She sends a postcard and a free cleaning kit.",
            "success": "She explains the letters, and you learn a good deal about eyes.",
            "mild_success": "She says it's standard. She looks at the chart a long while.",
            "mild_failure": "She changes the subject to your posture.",
            "failure": "She thinks you're wasting time.",
            "critical_failure": "She turns the chart over. The back says 'NOT YOU'.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
    ],
}
