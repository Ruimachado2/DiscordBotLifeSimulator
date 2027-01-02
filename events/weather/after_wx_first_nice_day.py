# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wx_first_nice_day [weather/first_nice_day.py]: light_it_with_confidence on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows wx_first_nice_day, when "light_it_with_confidence" went badly.

EVENT = {
    "id": "after_wx_first_nice_day",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "wx_first_nice_day",
        "option": "light_it_with_confidence",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Barbecue Remedial Class",
    "description": "**The barbecue you lit** is still being talked about. Someone, who didn't give their name, has signed you up for a Saturday class called 'Fire and Sausages for the Worried'.",
    "options": [
        {
            "label": "Attend the class",
            "description": "Don't be too proud.",
            "critical_success": "You're top of the class and win a fine pair of tongs and a cash prize.",
            "success": "You produce an evenly brown sausage and nearly cry.",
            "mild_success": "You pass, with a note about patience.",
            "mild_failure": "You're moved to the beginners of the beginners.",
            "failure": "The instructor confiscates your matches.",
            "critical_failure": "You set light to the certificate table. Yours was on it.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Redeem yourself at home",
            "description": "One more go, with everyone watching.",
            "critical_success": "Flawless. The same people who laughed are begging for seconds.",
            "success": "A very respectable chop.",
            "mild_success": "The food's fine after a finish in the oven.",
            "mild_failure": "The charcoal simply refuses.",
            "failure": "Your sleeve catches fire for a moment, very dramatically.",
            "critical_failure": "The smoke blankets the street's washing and you buy new sheets for three households.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M", "health": -15},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"success": {"neighbours": "+1"}, "critical_failure": {"neighbours": "-2"}},
        },
        {
            "label": "Declare yourself a salad person",
            "description": "And really mean it.",
            "critical_success": "Your salads are sensational and you're never handed tongs again.",
            "success": "You bring a crunchy bowl and are left in peace.",
            "mild_success": "It's mostly lettuce.",
            "mild_failure": "They put your salad on the barbecue.",
            "failure": "There's a slug in it, and everyone meets it.",
            "critical_failure": "Your dressing explodes in the heat and you're banned from that too.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
    ],
}
