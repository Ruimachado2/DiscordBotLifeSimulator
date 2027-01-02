# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_market_stall [geese/market_stall.py]: haggle_for_the_lucky_dip on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows geese_market_stall, when "haggle_for_the_lucky_dip" went badly.

EVENT = {
    "id": "after_geese_market_stall_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_market_stall",
        "option": "haggle_for_the_lucky_dip",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Yours, Definitely",
    "description": "Arguing prices with the geese went badly for you, and you've stayed away from their stall. But today you spot something in the box marked THINGS WE FOUND: **your very own favourite mug**, with the same little chip.",
    "options": [
        {
            "label": "Pay the asking price",
            "description": "No arguing this time.",
            "critical_success": "The stallholder is so pleased by your manners that the mug comes back filled with coins.",
            "success": "You pay, say thank you and have your mug again.",
            "mild_success": "It costs a bit more than a mug should.",
            "mild_failure": "The price goes up when they see your face.",
            "failure": "They sell it to the person in front.",
            "critical_failure": "You pay, and the handle comes off in your hand.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-S",
                "mild_failure": "-S",
                "critical_failure": "-M",
            },
            "standing": {"critical_success": {"geese": "+1"}, "success": {"geese": "+1"}},
        },
        {
            "label": "Prove it's yours",
            "description": "Describe the chip in detail.",
            "critical_success": "Your proof is perfect. They give it back for free, with a jar of chutney to say sorry.",
            "success": "The chip matches and the mug is yours.",
            "mild_success": "They agree it's probably yours, but charge you a small fee for finding it.",
            "mild_failure": "They say all chips look alike.",
            "failure": "You describe the wrong mug.",
            "critical_failure": "They decide you're a mug thief, and you pay a fine to leave.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_lost": {"mild_success": "-XS", "critical_failure": "-S"},
            "standing": {"critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Grab it and run",
            "description": "It's not stealing if it's yours.",
            "critical_success": "You're gone before the first honk, holding your mug high, and you never look back.",
            "success": "A clean getaway and a lovely cup of tea.",
            "mild_success": "You escape, leaving a shoe.",
            "mild_failure": "A goose has your trouser leg.",
            "failure": "They catch you and keep the mug.",
            "critical_failure": "The whole market honks, the mug smashes and you pay for the stall.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": "-S", "stress": 20},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": -110},
            "standing": {
                "success": {"geese": "-1"},
                "mild_success": {"geese": "-1"},
                "mild_failure": {"geese": "-1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
                "critical_success": {"geese": "-1"},
            },
        },
    ],
}
