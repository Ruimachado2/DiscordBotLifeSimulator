# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_holiday_spreadsheet [friends/holiday_spreadsheet.py]: fill_it_in_properly on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows friend_holiday_spreadsheet, when "fill_it_in_properly" went badly.

EVENT = {
    "id": "after_friend_holiday_spreadsheet_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_holiday_spreadsheet",
        "option": "fill_it_in_properly",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Read Only",
    "description": "Your last go at the holiday spreadsheet did real damage, and the group has taken action. You can now **only look at it, not change it**, and there is a new column next to your name headed 'Ways To Make It Up To Us'.",
    "options": [
        {
            "label": "Organise a day out",
            "description": "Plan something on paper, far away from spreadsheets.",
            "critical_success": "Your day out is so good that half the group wants it to be the holiday. You are proudly allowed to change the spreadsheet again.",
            "success": "Everyone has a lovely time and you're forgiven.",
            "mild_success": "A decent day, one wrong bus.",
            "mild_failure": "It rains on the wrong people.",
            "failure": "You book the wrong date.",
            "critical_failure": "You book forty tickets instead of four and have to eat the cost.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_lost": {"critical_failure": -210},
        },
        {
            "label": "Bring round a cake",
            "description": "Say sorry with a sponge cake.",
            "critical_success": "The cake is magnificent and the friend who made the spreadsheet cries into it. All is forgiven.",
            "success": "Cake solves most things, including this.",
            "mild_success": "They eat it and say they're 'still a bit hurt'.",
            "mild_failure": "Someone asks where this care was on tab three.",
            "failure": "You drop it on the step.",
            "critical_failure": "You ice 'sorry' on it, spelt wrong, and they screenshot it.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Ask to edit it again",
            "key": "request_edit_access",
            "description": "Argue that you've changed.",
            "critical_success": "You give such a convincing talk that you're made deputy keeper of the tabs.",
            "success": "You are allowed back in, with a warning.",
            "mild_success": "You're allowed to change one box.",
            "mild_failure": "Request declined.",
            "failure": "Request declined, with comments from everyone.",
            "critical_failure": "You guess the password, delete tab five and are removed from the group chat.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": 15, "social": "-S"},
            "checks": {"social": 1},
            "critical_failure_effects": {"social": -30},
        },
    ],
}
