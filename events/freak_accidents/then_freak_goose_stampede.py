# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_freak_goose_stampede [freak_accidents/after_freak_goose_stampede.py]: offer_them_tea_and_bread on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_freak_goose_stampede, when "offer_them_tea_and_bread" went well.

EVENT = {
    "id": "then_freak_goose_stampede",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_freak_goose_stampede",
        "option": "offer_them_tea_and_bread",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Your Name on a Loaf",
    "description": "The **goose officials enjoyed your hospitality**. Word at the pond is that yours is a house where an official can sit down. This morning a third one arrives, very senior, with his own napkin.",
    "options": [
        {
            "label": "Lay on a proper spread",
            "description": "Three kinds of loaf.",
            "critical_success": "He declares your table the finest in the parish and has it recorded. No goose will ever bother you for a form.",
            "success": "He eats well, bows and leaves you a smooth white stone.",
            "mild_success": "He is content, though he had expected a seeded one.",
            "mild_failure": "He inspects the crusts and sighs.",
            "failure": "The bread is a day old and it is noted.",
            "critical_failure": "He sends for colleagues. Your kitchen loses a teapot and all its dignity.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Ask a favour while he's here",
            "description": "Now or never.",
            "critical_success": "He grants it with a flourish: your lawn is declared off limits for goose business.",
            "success": "He will look into it, and, astonishingly, does.",
            "mild_success": "He grants half a favour.",
            "mild_failure": "He says favours are asked on alternate Fridays.",
            "failure": "He takes your request as a complaint.",
            "critical_failure": "He hisses so long that the tea goes cold and the napkin stays behind as evidence.",
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {
                "mild_failure": {"geese": "-1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Put up a 'full' sign",
            "description": "You can't feed the whole pond.",
            "critical_success": "He respects a household with limits and salutes the sign before he goes.",
            "success": "He reads it, nods and waddles off.",
            "mild_success": "He goes, after one biscuit for the road.",
            "mild_failure": "He stays and reads the sign again and again.",
            "failure": "He takes the sign as evidence.",
            "critical_failure": "He returns with the two earlier officials and they sit on your step till dark.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-1"}},
        },
    ],
}
