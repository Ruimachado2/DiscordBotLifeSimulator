# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_alien_saucer_parking_ticket [alien_abduction/after_alien_saucer_parking_ticket.py]: send_them_to_the_council on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_alien_saucer_parking_ticket, when "send_them_to_the_council" went badly.

EVENT = {
    "id": "then_alien_saucer_parking_ticket",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_alien_saucer_parking_ticket",
        "option": "send_them_to_the_council",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Prepared to Wait",
    "description": "You tried **sending the queuing saucers to the council**, and the town hall did not take them off your hands. They're back above your gate with deckchairs out, prepared to wait.",
    "options": [
        {
            "label": "Run a waiting room",
            "description": "Magazines, numbers on tickets, a jug of squash.",
            "critical_success": "The most contented queue in the universe. They drift off one by one, leaving generous tips.",
            "success": "It keeps them calm until somebody else takes them on.",
            "mild_success": "They wait nicely, but they're still there.",
            "mild_failure": "They fight over the one good magazine.",
            "failure": "Your squash short-circuits something.",
            "critical_failure": "More saucers arrive, having heard about the squash.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "March them to the town hall",
            "description": "In single file, you in front.",
            "critical_success": "The clerk is so impressed by the orderly line that they're all dealt with before lunch.",
            "success": "The town hall takes them in, a bit startled.",
            "mild_success": "Two are seen. One has the wrong form.",
            "mild_failure": "The doors close for lunch as you arrive.",
            "failure": "The saucers overshoot and queue at the chip shop.",
            "critical_failure": "One scrapes the town hall clock and you're billed.",
            "effects": {"fitness": "+S", "stress": "-M"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Write a sharp letter upstairs",
            "description": "Somebody senior must be responsible.",
            "critical_success": "A reply comes straight back, saying sorry. A man arrives and takes charge completely.",
            "success": "The letter does the trick and the sky clears.",
            "mild_success": "You get a note saying your letter arrived, with a number on it.",
            "mild_failure": "Your letter is sent to the Department of Ground Level.",
            "failure": "The saucers read it over your shoulder and are hurt.",
            "critical_failure": "You're appointed Acting Sky Warden, unpaid.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1},
        },
    ],
}
