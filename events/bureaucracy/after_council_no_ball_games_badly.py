# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_no_ball_games [bureaucracy/council_no_ball_games.py]: start_a_quiet_game_of_catch on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows council_no_ball_games, when "start_a_quiet_game_of_catch" went badly.

EVENT = {
    "id": "after_council_no_ball_games_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_no_ball_games",
        "option": "start_a_quiet_game_of_catch",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "What the Sign Forgot",
    "description": "Your quiet game of catch ended badly, so you've studied that sign on the green very closely. It says nothing whatever about **balloons**.",
    "options": [
        {
            "label": "Balloon volleyball",
            "description": "Allowed by the rules",
            "critical_success": "Half the town turns out. The warden checks the sign twice, then asks to be on your team.",
            "success": "A joyful afternoon, and nothing anyone can do about it.",
            "mild_success": "Fun until the wind gets up.",
            "mild_failure": "Someone rules that a round balloon is a ball.",
            "failure": "They all pop on the sign's corners.",
            "critical_failure": "The warden adds 'balloons' to the sign and fines you as the reason.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Protest by strolling",
            "description": "Far too much of it",
            "critical_success": "Your slow parade of strollers makes the paper. The sign is down by the weekend.",
            "success": "You stroll far more than anyone needs to. Others join in.",
            "mild_success": "You stroll alone but with feeling.",
            "mild_failure": "Your feet give up before the council does.",
            "failure": "You're timed and found to be merely average.",
            "critical_failure": "Forty people strolling too much wear a ditch in the grass, and you're sent the bill.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-M"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Ask for a rule change",
            "description": "With biscuits and a petition",
            "critical_success": "The petition is so polite that they replace the sign with PLEASE PLAY NICELY.",
            "success": "They agree to allow 'soft items'.",
            "mild_success": "They'll review it, which is something.",
            "mild_failure": "The review adds three new bans.",
            "failure": "Your petition is filed under 'balls', unread.",
            "critical_failure": "Your biscuits are confiscated and the green is closed for your own safety.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "honest",
            "standing": {"critical_success": {"council": "+1"}},
        },
    ],
}
