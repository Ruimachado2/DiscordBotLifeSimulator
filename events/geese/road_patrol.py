# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   road_sign [geese/road_sign.py]: carry on a win (in 4 to 10 days)
# --- End of story links ---

# You kept the road for them.

EVENT = {
    "id": "road_patrol",
    "followup_only": True,
    "once": True,
    "after": {"event": "road_sign", "option": "carry", "in_days": [4, 10], "outcome": "win"},
    "title": "Crossing Warden By Appointment",
    "description": "A scroll arrives, smelling of pond. The geese would like you as **permanent warden** of the crossing. There is a sash.",
    "options": [
        {
            "label": "Wear the sash",
            "description": "Accept the post.",
            "critical_success": "The sash comes with a pension, paid monthly in a sock. The first one is very full.",
            "success": "You're sworn in. Traffic respects you.",
            "mild_success": "The sash is small.",
            "mild_failure": "You have to work every hour of the day.",
            "failure": "The sash is damp and you catch a chill.",
            "critical_failure": "You're liable for every car in the county.",
            "money_gained": {"critical_success": "+L", "success": "+M"},
            "standing": {"success": {"neighbours": "+1"}},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Ask them to use the zebra crossing",
            "description": "It's right there.",
            "critical_success": "They try it, like it, and the whole town buys you drinks for getting the road back.",
            "success": "They agree to Tuesdays.",
            "mild_success": "They agree to think about it.",
            "mild_failure": "They're baffled.",
            "failure": "They're offended.",
            "critical_failure": "They now march up and down the zebra crossing for ever.",
            "checks": {"intelligence": 1},
            "standing": {
                "success": {"neighbours": "+2", "geese": "-1"},
                "failure": {"geese": "-1"},
            },
            "money_gained": {"critical_success": "+S"},
            "effects": {"social": "+L"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Politely decline",
            "description": "With a bow.",
            "critical_success": "Your bow is so fine they give you the sash anyway, to keep, and owe you a favour.",
            "success": "They understand.",
            "mild_success": "They understand, coolly.",
            "mild_failure": "The bow goes wrong.",
            "failure": "They take it badly.",
            "critical_failure": "They march to your house instead.",
            "money_gained": {"critical_success": "+S"},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
