# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_alien_stuck_tractor_beam [alien_abduction/after_alien_stuck_tractor_beam.py]: work_through_the_manual on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_alien_stuck_tractor_beam, when "work_through_the_manual" went badly.

EVENT = {
    "id": "then_alien_stuck_tractor_beam",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_alien_stuck_tractor_beam",
        "option": "work_through_the_manual",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Helpline Training",
    "description": "Your **work through the saucer's manual** went wrong in a way they haven't forgotten. A tiny envelope comes down on the string: you have been booked on their helpline training course.",
    "options": [
        {
            "label": "Attend and take notes",
            "description": "In the garden, on a folding chair.",
            "critical_success": "You come top of the class. They award you a glowing badge and a bonus.",
            "success": "You learn which button is which, at last.",
            "mild_success": "You pass, with a note about your tone.",
            "mild_failure": "The course is all chirps and you nod at the wrong ones.",
            "failure": "You press the practice button. It wasn't practice.",
            "critical_failure": "You're kept back for a second day, hovering.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Teach the course yourself",
            "description": "Attack is the best form of defence.",
            "critical_success": "Your lesson on 'turning it off and on' changes how their whole world works. They send a hamper.",
            "success": "They're politely impressed and take minutes.",
            "mild_success": "They listen, then correct you twice.",
            "mild_failure": "They ask a question you can't begin to answer.",
            "failure": "Your diagram is taken as a threat to their toaster.",
            "critical_failure": "The demonstration lifts your dustbin up into space.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Send it back unopened",
            "description": "Not your department.",
            "critical_success": "They respect the boundary so much that they apologise and mend your fence on the way out.",
            "success": "The string goes back up and stays up.",
            "mild_success": "They send it once more, with a smiley.",
            "mild_failure": "It comes down again, with a second envelope.",
            "failure": "A voice reads it to you through the letterbox.",
            "critical_failure": "They train you anyway, at four in the morning.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
