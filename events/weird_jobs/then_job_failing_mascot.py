# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_job_failing_mascot [weird_jobs/after_job_failing_mascot.py]: coach_them_again on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_job_failing_mascot, when "coach_them_again" went badly.

EVENT = {
    "id": "then_job_failing_mascot",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_job_failing_mascot",
        "option": "coach_them_again",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Crisis at the Turnips",
    "description": "**Your latest coaching didn't work.** The Damp Turnips are sitting in the clubhouse in the dark, talking about closing the club and playing whist, a card game, instead.",
    "options": [
        {
            "label": "Give a rousing speech",
            "description": "From inside the foam head",
            "critical_success": "They roar to their feet, the landlady cries and the supporters fill the tea tin just for you.",
            "success": "They agree to one more season.",
            "mild_success": "They agree to one more match.",
            "mild_failure": "From inside the foam head, only the word 'whist' can be heard.",
            "failure": "They give you some cards and you join the game.",
            "critical_failure": "You climb on a chair to finish and go through it, head first, and the chair needs replacing.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Play whist with them",
            "description": "Join in with them",
            "critical_success": "They laugh so much over the cards that they remember why they like each other, and you win the pot.",
            "success": "A lovely evening. Nobody talks about giving up.",
            "mild_success": "They're cheered, and keen on whist.",
            "mild_failure": "You beat your own partner's card.",
            "failure": "They decide they're better at whist and drop the rest.",
            "critical_failure": "The captain accuses you of cheating with the foam head.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Draw a new tactic",
            "description": "On a beer mat",
            "critical_success": "It's brilliant in its simplicity. They try it in the car park and dance about with hope.",
            "success": "They nod thoughtfully and keep the mat.",
            "mild_success": "It's sound, if you have thirteen players.",
            "mild_failure": "You can't read your own arrows.",
            "failure": "Someone's drink goes on it.",
            "critical_failure": "The beer mat shows them all running the wrong way, and they love it.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
    ],
}
