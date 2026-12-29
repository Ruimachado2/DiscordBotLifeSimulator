# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_guest_towels [home_life/guest_towels.py]: break_out_the_good_towel on a win (in 2 to 6 days)
# May book:
#   towel_return [home_life/towel_return.py]: fetch on a win (in 5 to 12 days)
# --- End of story links ---

# They liked it too much.

EVENT = {
    "id": "towel_gone",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "home_guest_towels",
        "option": "break_out_the_good_towel",
        "in_days": [2, 6],
        "outcome": "win",
    },
    "title": "Where Is The Good Towel?",
    "description": "The guests have gone home, and so has **the Good Towel**. There's a bow on the floor and nothing else.",
    "options": [
        {
            "label": "Go and fetch it",
            "description": "Knock on their door.",
            "critical_success": "They hand it back, laundered, with a hamper and an envelope for the shame.",
            "success": "You get it back.",
            "mild_success": "You get it back, damp.",
            "mild_failure": "They say it was a present.",
            "failure": "There's a row on the doorstep.",
            "critical_failure": "They've cut it into flannels.",
            "key": "fetch",
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
        {
            "label": "Let them keep it",
            "description": "It's only a towel.",
            "critical_success": "They're so ashamed that they send a whole bale of new ones and a cheque.",
            "success": "They send a lovely card.",
            "mild_success": "They never mention it.",
            "mild_failure": "They ask for the matching flannel.",
            "failure": "Somebody in the family hears.",
            "critical_failure": "Everyone in the family hears, and you're the one who gave it away.",
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Post a description",
            "description": "Missing: one towel.",
            "critical_success": "The town searches, and finds it wrapped round a lost brooch with a reward on it.",
            "success": "It turns up on the step overnight.",
            "mild_success": "It turns up, eventually.",
            "mild_failure": "Seven wrong towels turn up.",
            "failure": "The guests see the poster.",
            "critical_failure": "The poster says 'MISSING: GOOD' and a smudge. People think you mean yourself.",
            "money_gained": {"critical_success": "+L"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-M"},
        },
    ],
}
