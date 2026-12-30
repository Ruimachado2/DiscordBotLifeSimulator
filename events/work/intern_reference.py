# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_goose_intern [work/goose_intern.py]: mentor_him_properly on a win (in 8 to 20 days)
# May book:
#   work_goose_is_the_boss [work/goose_is_the_boss.py]: write_him_a_glowing_reference on a win (in 8 to 25 days), if its conditions hold
# --- End of story links ---

# The goose you mentored (work_goose_intern) has moved up in the world.

EVENT = {
    "id": "work_goose_intern_reference",
    "faction": "geese",
    "title": "The Intern Has Applied",
    "description": "That goose you mentored has applied for your boss's job. He has a very good CV, two printed spreadsheets and his blue lanyard, freshly ironed.\n\nHe needs a reference. He has left the form on your chair and is standing next to it.",
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {
        "flags": ["has_job"],
    },
    "once": True,
    "after": {
        "event": "work_goose_intern",
        "option": "mentor_him_properly",
        "outcome": "win",
        "in_days": [
            8,
            20,
        ],
    },
    "options": [
        {
            "label": "Write him a glowing reference",
            "description": "He has earned it. Probably.",
            "critical_success": "He gets the job, then promotes you with one honk. 'Forty geese answer one honk,' says Accounts, quietly. So does Payroll.",
            "success": "He gets the job and remembers who taught him formulas. A bonus appears.",
            "mild_success": "He gets a deputy post instead, and gives you a very small nod.",
            "mild_failure": "You spell 'punctual' wrong. He reads it, and looks at you for a long time.",
            "failure": "The reference is ignored and the goose blames your handwriting.",
            "critical_failure": "You write 'bites' in the box for strengths. He reads it out to everybody.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "money": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "critical_success_sets": {
                "income": "+3",
            },
        },
        {
            "label": "Tell him he isn't ready",
            "conduct": "honest",
            "description": "Honest feedback. To a goose.",
            "critical_success": "He thinks about it for a full minute, then enrols on a leadership course and thanks you in a card.",
            "success": "He takes it well, hisses only once and asks for more mentoring.",
            "mild_success": "He accepts it, but your sandwich is gone by lunch.",
            "mild_failure": "He sulks under your desk for the rest of the week.",
            "failure": "He remembers every word. Geese do.",
            "critical_failure": "He gets the job anyway, and your first meeting with him is about tone.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "intelligence": "+S",
                "social": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
        },
        {
            "label": "Apply for the job yourself",
            "description": "Against your own intern.",
            "critical_success": "You beat him in the interview and he applauds with both wings. Then he asks to be your deputy.",
            "success": "You get it, narrowly. The goose takes it like a professional.",
            "mild_success": "You get half of it, shared with the goose. He has taken the window.",
            "mild_failure": "He gets it. He is very gracious, which is worse.",
            "failure": "Your interview is interrupted by hissing from under the table.",
            "critical_failure": "He gets it and your first task is to fetch his sandwich.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "money": "+S",
            },
            "sets": {
                "income": "+3",
            },
            "failure_effects": {
                "happiness": "-M",
            },
        },
    ],
}
