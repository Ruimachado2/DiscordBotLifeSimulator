# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_failing_mascot [weird_jobs/failing_team_mascot.py]: secretly_coach_the_team on a win (in 2 to 8 days)
# May book:
#   then_job_failing_mascot [weird_jobs/then_job_failing_mascot.py]: coach_them_again on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows job_failing_mascot, when "secretly_coach_the_team" went well.

EVENT = {
    "id": "after_job_failing_mascot",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "job_failing_mascot",
        "option": "secretly_coach_the_team",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Turnips Want Their Coach",
    "description": "**Your whispered coaching from inside the turnip made the Damp Turnips play much better than usual.** The captain is on your step with the foam head under her arm, asking what happens next.",
    "options": [
        {
            "label": "Coach them again",
            "description": "One match at a time.",
            "critical_success": "They win by three, and the club pays you with the entire contents of the tea tin.",
            "success": "A proper victory. The town honks its horns.",
            "mild_success": "They draw, and celebrate as if they'd won the world.",
            "mild_failure": "They do exactly what you said, a week too late.",
            "failure": "The other side has brought a turnip of their own.",
            "critical_failure": "The other team work out your plan and your team lose by eleven.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Run a fitness session",
            "description": "Legs first.",
            "critical_success": "They're transformed, and so are you. Somebody actually sprints.",
            "success": "A sweaty, cheerful evening.",
            "mild_success": "Half of them lie down, but they mean it.",
            "mild_failure": "You demonstrate a stretch and stay there.",
            "failure": "The captain outruns you and keeps going home.",
            "critical_failure": "The goalposts fall on the kit bag and you're under the goalposts.",
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": "-S", "stress": 15},
            "checks": {"fitness": 1},
        },
        {
            "label": "Return to being the turnip",
            "description": "The head suits you.",
            "critical_success": "You dance so joyfully that the crowd doubles and the club sends you a share of the ticket money.",
            "success": "You wave your leaves and the fans love it.",
            "mild_success": "It's warm in there, but they like you.",
            "mild_failure": "A dog gets very interested in your turnip roots.",
            "failure": "The team keeps asking the turnip for advice mid-match.",
            "critical_failure": "The head gets stuck, and you go home on the bus as you are.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
