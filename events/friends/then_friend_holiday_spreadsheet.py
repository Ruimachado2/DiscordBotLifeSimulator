# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_friend_holiday_spreadsheet [friends/after_friend_holiday_spreadsheet.py]: define_the_vibes on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_friend_holiday_spreadsheet, when "define_the_vibes" went badly.

EVENT = {
    "id": "then_friend_holiday_spreadsheet",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_friend_holiday_spreadsheet",
        "option": "define_the_vibes",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Peace Talks",
    "description": "Your **guide to the holiday Vibes** caused trouble, and the group chat has not recovered. The organiser has sent you a private message: 'You broke it. You fix it. Sincerely, with a kiss.'",
    "options": [
        {
            "label": "Draft a peace treaty",
            "description": "Rules, signatures, biscuits.",
            "critical_success": "Everyone signs at once. The organiser is so grateful that your share of the deposit is paid for you.",
            "success": "Accepted with two small changes. Harmony returns.",
            "mild_success": "Signed by most. One holds out over breakfast times.",
            "mild_failure": "Rule four starts a new argument.",
            "failure": "Somebody edits it while you sleep.",
            "critical_failure": "It becomes an eighth tab, and you alone must look after it.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Delete the Vibes tab",
            "description": "What vibes?",
            "critical_success": "Nobody notices, and the whole mood lifts as if by magic.",
            "success": "It's gone. A few hearts appear in the chat.",
            "mild_success": "It's gone, but someone asks where the Vibes went.",
            "mild_failure": "It comes back from the saved history, with comments.",
            "failure": "You delete the flights tab by mistake.",
            "critical_failure": "You wipe the whole spreadsheet and they make you type it all again.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+L", "social": "-S"},
            "conduct": "shifty",
        },
        {
            "label": "Apologise with snacks",
            "description": "Food before words.",
            "critical_success": "One tray of brownies and they are all friends again, and you most of all.",
            "success": "Munching is heard. So is forgiveness.",
            "mild_success": "They eat them while still being a bit cross.",
            "mild_failure": "You forget who can't have nuts.",
            "failure": "The brownies arrive as a single brown brick.",
            "critical_failure": "The snacks are claimed by one side and the other declares war.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
    ],
}
