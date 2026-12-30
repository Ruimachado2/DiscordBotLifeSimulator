# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_school_wrong_exam_room [school/after_school_wrong_exam_room.py]: go_and_actually_learn on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_school_wrong_exam_room, when "go_and_actually_learn" went badly.

EVENT = {
    "id": "then_school_wrong_exam_room",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_school_wrong_exam_room",
        "option": "go_and_actually_learn",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "Señor Calcetín",
    "description": "Your **lunchtime Spanish did not go to plan**. The teacher has decided the trouble is shyness, and has brought in a sock puppet who speaks no English at all.",
    "options": [
        {
            "label": "Chat to the sock",
            "description": "No one need ever know",
            "critical_success": "Within the week you and the sock are arguing about football in fluent Spanish.",
            "success": "You hold a whole conversation about breakfast. The sock is impressed.",
            "mild_success": "You manage hello, your name and a sandwich.",
            "mild_failure": "The sock asks something twice and you say yes to it.",
            "failure": "You answer the teacher instead of the sock, which is against the rules.",
            "critical_failure": "A crowd gathers at the window to watch you apologise to a sock.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Do your own puppet",
            "description": "Fight sock with sock",
            "critical_success": "Your glove and the sock stage a drama so good that the teacher puts it on at assembly, to cheers.",
            "success": "Two puppets, one good laugh, several new words.",
            "mild_success": "Your glove only knows 'sandwich', but delivers it with feeling.",
            "mild_failure": "The puppets fall out and lessons end early.",
            "failure": "Your sock turns out to still smell of games.",
            "critical_failure": "The sock takes your glove's side against you.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Revise on your own",
            "description": "Books don't have faces",
            "critical_success": "You work through the whole book at home and astonish everyone on Friday.",
            "success": "A quiet hour with flashcards does you good.",
            "mild_success": "You learn the days of the week, mostly in order.",
            "mild_failure": "You learn the word for flashcard.",
            "failure": "You fall asleep on the book and wake up with verbs on your cheek.",
            "critical_failure": "You revise diligently all weekend from the Italian one.",
            "effects": {"intelligence": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
