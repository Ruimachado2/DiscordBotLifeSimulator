# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_haircut_opinion [friends/haircut_opinion.py]: get_one_yourself on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows friend_haircut_opinion, when "get_one_yourself" went badly.

EVENT = {
    "id": "after_friend_haircut_opinion",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_haircut_opinion",
        "option": "get_one_yourself",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Hat Circle",
    "description": "The **haircut you got to match** went badly wrong. Your friend, who has had second thoughts about theirs, suggests forming a support group. First meeting: the pub, hats compulsory.",
    "options": [
        {
            "label": "Go and reveal",
            "description": "Hats off, together.",
            "critical_success": "Everyone is crying with laughter, and by closing time a hairdresser at the next table fixes you both for free.",
            "success": "A good laugh, and it stops mattering.",
            "mild_success": "You lift the brim briefly, then put it back.",
            "mild_failure": "Yours gets the bigger gasp.",
            "failure": "A photo is taken.",
            "critical_failure": "The photo goes on the pub wall, permanently.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-XS"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Pay for a proper fix",
            "description": "A real salon this time.",
            "critical_success": "The stylist works wonders, and you leave looking better than before all this.",
            "success": "A tidy rescue. You look like yourself again.",
            "mild_success": "Shorter, but even.",
            "mild_failure": "They can only suggest waiting.",
            "failure": "The fix needs a fix.",
            "critical_failure": "You leave with less hair and less money, and more hat.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Knit matching hats",
            "description": "Make it a club.",
            "critical_success": "The hats are so good that people with fine hair want to join, and buy them off you.",
            "success": "Two splendid hats and a lot of giggling.",
            "mild_success": "The hats are lopsided, like what's under them.",
            "mild_failure": "The wool itches the bald bits.",
            "failure": "Yours unravels in the soup.",
            "critical_failure": "The pub mistakes you for a tea cosy delivery, and keeps the hats.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S", "success": "+XS"},
        },
    ],
}
