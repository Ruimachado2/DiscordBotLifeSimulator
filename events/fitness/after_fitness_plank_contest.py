# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_plank_contest [fitness/plank_contest.py]: referee_the_contest on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_plank_contest, when "referee_the_contest" went well.

EVENT = {
    "id": "after_fitness_plank_contest",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_plank_contest",
        "option": "referee_the_contest",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["has_job"]},
    "title": "The Fair One",
    "description": "You **refereed the plank-off** and nobody stormed out, which is now legend. Someone you used to see by the fridge leaderboard has asked you to settle an even bigger dispute: whose turn it is to have the window desk.",
    "options": [
        {
            "label": "Hold a hearing",
            "description": "Bring the clipboard.",
            "critical_success": "Your ruling is so wise that both sides buy you lunch for a week, and one slips you a voucher.",
            "success": "A fair result and two calm people.",
            "mild_success": "They agree to a timetable, though they don't like it.",
            "mild_failure": "The hearing needs a second hearing.",
            "failure": "Both sides decide you're biased.",
            "critical_failure": "The window gets broken in the debate, and you're asked to chip in.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Settle it by plank",
            "description": "It's tradition.",
            "critical_success": "The longest plank in history. Everyone's fitter and friends again.",
            "success": "A quick, clean contest with a clear winner.",
            "mild_success": "It's a draw, so they share.",
            "mild_failure": "One of them brings a hidden cushion.",
            "failure": "Both collapse and blame the carpet, then you.",
            "critical_failure": "The desk itself is planked on and gives way.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
            "checks": {"social": 1},
        },
        {
            "label": "Stay out of it",
            "description": "You've done your service.",
            "critical_success": "They're so surprised that they sort it out themselves and send you flowers.",
            "success": "The argument moves to someone else.",
            "mild_success": "You're consulted only twice more.",
            "mild_failure": "They each tell you their side, at length.",
            "failure": "You're quoted as agreeing with both.",
            "critical_failure": "You're named as the reason it was never settled, in writing.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
