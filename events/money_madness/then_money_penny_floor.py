# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_money_penny_floor [money_madness/after_money_penny_floor.py]: negotiate_for_him on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_money_penny_floor, when "negotiate_for_him" went badly.

EVENT = {
    "id": "then_money_penny_floor",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_money_penny_floor",
        "option": "negotiate_for_him",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Night School",
    "description": "Your negotiating for the bank manager went badly. Without being asked, he has put your name down for **negotiating night school**.",
    "options": [
        {
            "label": "Go to the classes",
            "description": "Learn from your errors",
            "critical_success": "You graduate top, and on the walk home you talk a greengrocer into paying you to take his plums.",
            "success": "You learn to say 'no' and mean it.",
            "mild_success": "You learn to say 'maybe' firmly.",
            "mild_failure": "You pay full price for the textbook twice.",
            "failure": "You are haggled out of your own chair.",
            "critical_failure": "The teacher talks you into paying for the whole class.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Seek a rematch",
            "description": "Practise on the floor",
            "critical_success": "You flatten all comers, and the manager pays you in crisp notes and tells you all is forgiven.",
            "success": "You hold your ground beautifully.",
            "mild_success": "An honourable draw.",
            "mild_failure": "They bring friends.",
            "failure": "You give away your left glove.",
            "critical_failure": "You somehow promise a stranger your Saturdays for a year.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Send him an apology card",
            "description": "Hang up your silver tongue",
            "critical_success": "He is so moved that he sends you a small jar of pennies and his warmest regards.",
            "success": "He accepts it gracefully.",
            "mild_success": "He accepts it, and counts it.",
            "mild_failure": "He replies with a counter-apology to negotiate.",
            "failure": "He invoices you for reading it.",
            "critical_failure": "He frames it over the till as a warning to others.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-XS"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"failure": "-XS"},
        },
    ],
}
