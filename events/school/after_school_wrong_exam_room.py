# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   school_wrong_exam_room [school/wrong_exam_room.py]: do_the_spanish_paper_anyway on a loss (in 2 to 8 days)
# May book:
#   then_school_wrong_exam_room [school/then_school_wrong_exam_room.py]: go_and_actually_learn on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows school_wrong_exam_room, when "do_the_spanish_paper_anyway" went badly.

EVENT = {
    "id": "after_school_wrong_exam_room",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "school_wrong_exam_room",
        "option": "do_the_spanish_paper_anyway",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "Spanish Catch-up",
    "description": "Sitting the Spanish paper by mistake went **about as well as you'd think**. The languages department has seen it, and you are booked in for lunchtime help.",
    "options": [
        {
            "label": "Go and actually learn",
            "description": "Start with hello.",
            "critical_success": "It clicks. By the end of the week you are chattering away and the teacher is astonished.",
            "success": "You learn a solid handful of phrases.",
            "mild_success": "You learn to order one sandwich.",
            "mild_failure": "You learn the word for sandwich, and nothing else.",
            "failure": "You keep answering in French you don't know either.",
            "critical_failure": "You tell the teacher something so rude, by accident, that there's a letter home.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Explain you're a Geography person",
            "description": "Bring a map as proof.",
            "critical_success": "The teacher shows you Spain on it, you chat for an hour and you come away knowing both.",
            "success": "They laugh and let you off.",
            "mild_success": "They let you off if you name one river.",
            "mild_failure": "They ask you to name it in Spanish.",
            "failure": "Your map is of the bus routes.",
            "critical_failure": "You are signed up for extra Geography as well.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "honest",
        },
        {
            "label": "Skip it and hide in the library",
            "description": "Silence, beanbags, no verbs.",
            "critical_success": "You find a brilliant book and come out wiser and rested.",
            "success": "A peaceful lunchtime.",
            "mild_success": "Peaceful, until the bell.",
            "mild_failure": "The only free seat is in the Spanish section.",
            "failure": "The librarian walks you to the lesson.",
            "critical_failure": "You doze off and miss the whole afternoon, and everyone hears why.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
        },
    ],
}
