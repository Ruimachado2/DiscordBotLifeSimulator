# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_puddle_inspector [weird_jobs/puddle_inspector.py]: rate_every_puddle_in_town on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows job_puddle_inspector, when "rate_every_puddle_in_town" went badly.

EVENT = {
    "id": "after_job_puddle_inspector",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "job_puddle_inspector",
        "option": "rate_every_puddle_in_town",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Council Wants the Notes",
    "description": "**Your unlucky survey of every puddle in town** has reached the council. They've opened a file, booked a room and would like you to tell them what you found. Some pages are still wet.",
    "options": [
        {
            "label": "Present with confidence",
            "description": "Charts drawn from memory.",
            "critical_success": "The council funds a whole Puddle Department and pays you a consultant's fee.",
            "success": "They nod seriously and pay your costs.",
            "mild_success": "They approve one puddle.",
            "mild_failure": "A councillor asks why one puddle is in there twice.",
            "failure": "Your pages stick together at the crucial moment.",
            "critical_failure": "Your chart is shown to be the same puddle forty times, and they invoice you for the room.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "success": {"council": "+1"},
                "failure": {"council": "-1"},
                "critical_failure": {"council": "-2"},
            },
        },
        {
            "label": "Redo it properly first",
            "description": "Back out with the ruler.",
            "critical_success": "Your new numbers are perfect and the council gives you a medal and a cheque.",
            "success": "A dry, tidy, accurate report.",
            "mild_success": "You get half of them measured.",
            "mild_failure": "It hasn't rained. There's nothing to measure.",
            "failure": "You fall in puddle number one.",
            "critical_failure": "You find the big one by the chemist has grown, and it takes your ruler, shoe and dignity.",
            "effects": {"intelligence": "+M", "fitness": "+S"},
            "failure_effects": {"stress": 20, "health": "-S"},
            "checks": {"fitness": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Say water damaged the notes",
            "key": "plead_water_damage",
            "description": "Which is true.",
            "critical_success": "They're so sympathetic that they pay you anyway, for your suffering.",
            "success": "The file is closed with a damp stamp.",
            "mild_success": "They give you more time, until the next rain.",
            "mild_failure": "They hand you a hair dryer and a chair.",
            "failure": "They find the pages perfectly readable.",
            "critical_failure": "They ask you to read the soggy pages aloud, all of them, to the public gallery.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
    ],
}
