# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fair_helter_skelter [funfair/helter_skelter.py]: down_head_first on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows fair_helter_skelter, when "down_head_first" went badly.

EVENT = {
    "id": "after_fair_helter_skelter_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fair_helter_skelter",
        "option": "down_head_first",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "Souvenir Mug",
    "description": "Your head-first trip down the helter-skelter ended badly, and somebody took a photo at the worst moment. The stall by the gate is now selling **mugs with your face on**, mouth open, and they are selling very fast.",
    "options": [
        {
            "label": "Ask for a cut",
            "description": "It's your face, after all.",
            "critical_success": "The stallholder agrees to halves and you're earning from tea drinkers all over town.",
            "success": "A fair share of the takings.",
            "mild_success": "A few coins and a free mug.",
            "mild_failure": "They point out it's their camera.",
            "failure": "You're talked into buying ten.",
            "critical_failure": "They print a second design, on a tea towel, and charge you for the first.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Buy every last one",
            "description": "Get them off the streets.",
            "critical_success": "The stallholder gives you the lot for next to nothing, and you find one has a rare printing mistake that a collector wants.",
            "success": "The mugs are yours and the shame is over.",
            "mild_success": "You get most of them.",
            "mild_failure": "They print more while you watch.",
            "failure": "It costs far more than you thought.",
            "critical_failure": "The box bursts, the mugs smash and there's now a photo of that too.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-M",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Sign them",
            "description": "Enjoy being famous.",
            "critical_success": "Fans queue round the carousel and the brass band plays you a fanfare.",
            "success": "People love a good sport.",
            "mild_success": "A few sign-ups and a sore wrist.",
            "mild_failure": "Nobody wants a signature, just the mug.",
            "failure": "Your pen smudges and they ask for refunds.",
            "critical_failure": "A small child says you're not the person on the mug, who looked happier.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
