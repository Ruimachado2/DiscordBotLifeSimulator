# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_late_shadow [supernatural/late_shadow.py]: ask_it_politely_to_be_on_time on a loss (in 2 to 8 days)
# May book:
#   then_super_late_shadow [supernatural/then_super_late_shadow.py]: race_it_to_the_shops on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows super_late_shadow, when "ask_it_politely_to_be_on_time" went badly.

EVENT = {
    "id": "after_super_late_shadow",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_late_shadow",
        "option": "ask_it_politely_to_be_on_time",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Word From Your Shadow",
    "description": "**You asked your late shadow to be on time, and it has clearly been thinking about it a lot.** This morning it has turned up early, ahead of you, and is standing on the wall with its arms folded.",
    "options": [
        {
            "label": "Apologise to it",
            "description": "You may have been a bit rude.",
            "critical_success": "It unfolds its arms and gives you a hug you can only see. You move as one all day.",
            "success": "It forgives you and falls into step.",
            "mild_success": "It forgives you, but stays half a pace behind to make a point.",
            "mild_failure": "It turns its back. It's hard to tell, but you can tell.",
            "failure": "It waits until you've finished, then wanders off to lunch.",
            "critical_failure": "It does a long, unkind impression of you apologising.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Ask what keeps it so busy",
            "description": "There must be a reason.",
            "critical_success": "It acts it out in shadow puppets, and it's the most charming thing you've ever seen. You feel you understand something.",
            "success": "It mimes a very full diary. You agree a timetable.",
            "mild_success": "You understand a bit of it: something about a sundial.",
            "mild_failure": "Its mime goes on for an hour and you guess wrong every time.",
            "failure": "It thinks you're being nosy and makes a rude shadow rabbit.",
            "critical_failure": "It hands you its duties, and you spend the day being dim and flat on the pavement.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Race it to the shops",
            "description": "Settle it properly.",
            "critical_success": "You beat your own shadow, which nobody has managed before, and it shakes your hand.",
            "success": "A close, silly race that leaves you both in a good mood.",
            "mild_success": "It's a draw, as anyone might have guessed.",
            "mild_failure": "The sun goes in, so it wins without really trying.",
            "failure": "You trip while looking behind you.",
            "critical_failure": "It takes a short cut through a wall and you follow. You do not fit.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15},
            "checks": {"fitness": 1},
        },
    ],
}
