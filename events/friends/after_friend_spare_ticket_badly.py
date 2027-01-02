# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_spare_ticket [friends/spare_ticket.py]: draw_straws on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows friend_spare_ticket, when "draw_straws" went badly.

EVENT = {
    "id": "after_friend_spare_ticket_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_spare_ticket",
        "option": "draw_straws",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Peace Picnic",
    "description": "Drawing straws for that spare ticket caused a big argument, and it still isn't over. So you've been asked to bring everyone together for **a peace picnic**, with no straws of any kind.",
    "options": [
        {
            "label": "Bake a shared cake",
            "description": "One cake, cut with great care.",
            "critical_success": "The slices are so exact that they're moved to tears and everyone hugs.",
            "success": "Cake heals. They're all chatting by the second slice.",
            "mild_success": "Peace again, with crumbs.",
            "mild_failure": "Someone says their slice is smaller.",
            "failure": "The cake is dropped and each blames another.",
            "critical_failure": "The cake ends up thrown, and you're buying a new picnic blanket.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Plan a treat for all",
            "description": "Four of something this time.",
            "critical_success": "Four seats at a comedy night, and a two-for-one deal means it costs you pennies. It's the best night in years.",
            "success": "A happy outing with enough for everyone.",
            "mild_success": "Fine, though one of them wanted the aisle.",
            "mild_failure": "You can only find three.",
            "failure": "The show is cancelled and your money isn't returned.",
            "critical_failure": "You book it for the wrong town.",
            "effects": {"social": "+L"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Let them sort it out",
            "description": "Eat your sandwiches and say nothing.",
            "critical_success": "Left alone, they make it up in five minutes and thank you for your wisdom.",
            "success": "They work it out between themselves.",
            "mild_success": "An uneasy peace over scotch eggs.",
            "mild_failure": "Three silent people and you.",
            "failure": "The argument moves on to who brought the napkins.",
            "critical_failure": "All three decide it was your fault and go home together.",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S", "stress": 15},
        },
    ],
}
