# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   treasure_gull [treasure_map/gull.py]: let_it_keep_the_map on a win (in 2 to 8 days)
# --- End of story links ---

# Follows treasure_gull, when "let_it_keep_the_map" went well.

EVENT = {
    "id": "after_treasure_gull",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "treasure_gull",
        "option": "let_it_keep_the_map",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Gull's Respect",
    "description": "The gull you **let keep the map** clearly thinks very well of you. It's on your windowsill with an invitation, written in chips: the gulls are holding a dinner, and you're the only person ever asked.",
    "options": [
        {
            "label": "Attend the dinner",
            "description": "Dress warmly and bring ketchup.",
            "critical_success": "You're made an honorary gull, and they present you with a purse they've 'found'.",
            "success": "A splendid evening of chips and screaming.",
            "mild_success": "It's cold, loud and oddly moving.",
            "mild_failure": "They expect you to bring the second course.",
            "failure": "They eat your scarf.",
            "critical_failure": "You make a toast with your mouth open and lose your supper, your hat and your dignity.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Ask after the chest",
            "description": "The map had rays coming out of it.",
            "critical_success": "It leads you to a tin box of old coins that was nowhere on any map.",
            "success": "It leads you to a very nice two-pound coin.",
            "mild_success": "It shows you where the best bins are.",
            "mild_failure": "It charges one sandwich per hint and gives no hints.",
            "failure": "It leads you into the harbour mud.",
            "critical_failure": "It takes your sandwiches, your purse and a short victory flight.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L", "success": "+XS"},
            "money_lost": {"failure": "-XS", "critical_failure": "-M"},
        },
        {
            "label": "Decline with a bow",
            "description": "Keep it formal.",
            "critical_success": "Your bow is so correct that the gulls leave your head alone for life.",
            "success": "It bows back. Good terms all round.",
            "mild_success": "It looks a little hurt, but accepts.",
            "mild_failure": "It tells you exactly what it thinks, loudly.",
            "failure": "It takes your lunch on the way out.",
            "critical_failure": "The whole colony spends the week redecorating your front door.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
