# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_cheese_chase [sports_and_competitions/cheese_chase.py]: roll_down_like_a_log on a loss (in 2 to 8 days)
# May book:
#   then_sport_cheese_chase [sports_and_competitions/then_sport_cheese_chase.py]: go_as_a_commentator on a win (in 2 to 8 days)
# --- End of story links ---

# Follows sport_cheese_chase, when "roll_down_like_a_log" went badly.

EVENT = {
    "id": "after_sport_cheese_chase",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sport_cheese_chase",
        "option": "roll_down_like_a_log",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Human Log",
    "description": "Your attempt to roll after the cheese like a log **went badly off course**. People keep sharing the video, and Lower Wobbling wants you back for a rematch.",
    "options": [
        {
            "label": "Train properly this time",
            "description": "Hills, stretches, helmet.",
            "critical_success": "You roll like a champion, straight and true, and win the cheese and a very large cash prize.",
            "success": "A clean run and a proud finish.",
            "mild_success": "You arrive somewhere near the bottom.",
            "mild_failure": "You train on the wrong sort of hill.",
            "failure": "You pull something while stretching.",
            "critical_failure": "You roll off your practice hill, through a greenhouse and into hospital, and pay for the glass.",
            "critical_success_effects": {"money": 200},
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": "-M"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": -90},
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Go as a commentator",
            "description": "You know what can go wrong.",
            "critical_success": "Your commentary is so good that local radio pays you and asks for next year.",
            "success": "The crowd listens to every word you say.",
            "mild_success": "You describe the cheese rather well.",
            "mild_failure": "You lose sight of the cheese and describe a hedge.",
            "failure": "You remember your own roll while on the radio, and cry.",
            "critical_failure": "You drop the microphone and it follows the cheese down the hill.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Decline and watch with a sandwich",
            "description": "Dignity, at last.",
            "critical_success": "You find the perfect spot, and the winning cheese rolls to a gentle stop at your feet. Yours, they say.",
            "success": "A lovely day out, and you never fall over once.",
            "mild_success": "Lovely, apart from the chanting of your name.",
            "mild_failure": "People keep asking you to roll for them.",
            "failure": "A runner lands on your sandwich.",
            "critical_failure": "You stand up to leave, slip and roll the whole hill anyway.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
