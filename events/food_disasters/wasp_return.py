# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_wasp_union [food_disasters/wasp_union.py]: negotiate on a win (in 4 to 10 days)
# May book:
#   food_wasp_arrest [food_disasters/wasp_arrest.py]: ask_for_guard_duty on a win (in 3 to 9 days)
# --- End of story links ---

# The Wasps Keep Their Word

EVENT = {
    "id": "food_wasp_delivery",
    "title": "The Wasps Keep Their Word",
    "after": {
        "event": "food_wasp_union",
        "option": "negotiate",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "once": True,
    "description": "The wasp with the tiny clipboard is back at your window. The jam was excellent, the members have voted, and there is a clause about what they do for you in return.",
    "options": [
        {
            "label": "Ask for guard duty",
            "description": "Nobody gets near your picnic.",
            "critical_success": "Your picnic is the safest event in the county. A passing pest firm pays to learn how.",
            "success": "You eat outdoors in complete peace.",
            "mild_success": "They guard the sandwiches but not the drinks.",
            "mild_failure": "They guard the picnic from you.",
            "failure": "A shift change happens in your hair.",
            "critical_failure": "They arrest the vicar.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Renegotiate",
            "description": "Surely you can get more.",
            "critical_success": "You emerge with a lifetime of pollination and a small share of everyone else's jam.",
            "success": "Better terms. The clipboard is signed.",
            "mild_success": "You gain one minor clause.",
            "mild_failure": "They walk out for tea.",
            "failure": "They follow every rule very exactly, and buzz very slowly at you.",
            "critical_failure": "An all-out strike, on your head.",
            "checks": {"social": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Thank them and close the window",
            "description": "Stop while you are winning.",
            "critical_success": "They leave a tiny jar of something golden on the sill, and it is superb.",
            "success": "They salute and go.",
            "mild_success": "They go, after reading you the minutes.",
            "mild_failure": "One was already indoors.",
            "failure": "They take it as a snub.",
            "critical_failure": "The clipboard comes through the letterbox, followed by the branch.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
