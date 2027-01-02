# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   activity_course [activities/course.py]: sign_up_for_an_evening_course on a win (in 4 days)
# --- End of story links ---

# Exam Night
# Follows the evening course from /activity.

EVENT = {
    "id": "course_exam",
    "followup_only": True,
    "title": "Exam Night",
    "description": (
        "The evening course exam is tonight. The hall smells of pencils and "
        "fear. The tutor taps the clock in a way that feels personal.\n\n"
        "Pass, and you get a certificate with a gold sticker on it."
    ),
    "options": [
        {
            "label": "Revise all afternoon",
            "description": "Notes, highlighters and far too much tea.",
            "critical_success": "Every question is one you revised. You finish early, hand it in with a flourish and get the top mark in the class. Gold sticker secured.",
            "success": "All that revision pays off. You pass comfortably and the certificate is yours, gold sticker and all.",
            "mild_success": "You pass, just. The certificate's sticker is slightly crooked, but it's gold and it's yours.",
            "mild_failure": "You revised the wrong chapter with great care. You fail by two marks and the gold sticker stays in the tutor's drawer.",
            "failure": "You drink so much tea revising that you spend half the exam in the toilets. You fail.",
            "critical_failure": "You fall asleep on your notes and miss the exam completely. The tutor posts your certificate to someone else out of spite.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+S", "intelligence": "+M", "academics": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["course_certificate"]},
        },
        {
            "label": "Just have a go",
            "key": "wing_it",
            "description": "Just try it without studying. You went to some of the classes.",
            "critical_success": "Somehow every answer just appears in your head. You pass with flying colours and nobody, including you, knows how.",
            "success": "You bluff your way through with confidence and a bit of luck. You pass! The certificate is yours.",
            "mild_success": "You only just pass by writing very long answers to the questions you understood. The certificate is yours.",
            "mild_failure": "You write a beautiful essay about the wrong topic. The tutor gives you a point for handwriting. You fail.",
            "failure": "You turn over the paper and recognise nothing. Not one word. You draw a little horse and leave. You fail.",
            "critical_failure": "You confidently answer all the questions from last year's paper. The tutor frames it as a warning to others. You fail.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "intelligence": "+S", "academics": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "sets": {"flags": ["course_certificate"]},
        },
    ],
}
