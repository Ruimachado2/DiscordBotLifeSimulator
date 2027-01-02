# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_ghost_loyalty_card [supernatural/ghost_loyalty_card.py]: buy_it_a_biscuit on a win (in 2 to 8 days)
# --- End of story links ---

# Follows super_ghost_loyalty_card, when "buy_it_a_biscuit" went well.

EVENT = {
    "id": "after_super_ghost_loyalty_card_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_ghost_loyalty_card",
        "option": "buy_it_a_biscuit",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Your Turn",
    "description": "After the biscuit you bought for **whoever's been using your loyalty card**, the barista waves you over. There's a drink waiting, already paid for, with your name spelt carefully on the cup.\n\nUnderneath, in wobbly writing: 'My turn.'",
    "options": [
        {
            "label": "Drink it at its table",
            "description": "Two chairs, one cup, one empty seat.",
            "critical_success": "You sit for an hour in the warmest, kindest silence you've ever known, and leave feeling wonderful.",
            "success": "A pleasant half hour of sitting together quietly.",
            "mild_success": "Nice coffee. A bit of a chill on the left.",
            "mild_failure": "You chatter nervously and the chill moves to another table.",
            "failure": "The drink goes cold in your hand, very fast.",
            "critical_failure": "Other customers think your date never turned up, and one offers you a tissue and a leaflet.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Buy the next round",
            "description": "You can't be outdone.",
            "critical_success": "The kindness goes back and forth until the whole queue is at it. The barista names a blend after you.",
            "success": "It's a lovely little habit now.",
            "mild_success": "You buy a round and get a faint breeze of thanks.",
            "mild_failure": "It insists on paying next, and it has your card.",
            "failure": "You're stuck buying drinks back and forth, and it costs you all week.",
            "critical_failure": "The ghost orders for every friend it has. There are a lot of them, and the bill is yours.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Ask who it is",
            "description": "Very gently, on a napkin.",
            "critical_success": "It writes back a long, funny account of the best coffee it ever had. You keep the napkins for ever.",
            "success": "An initial and a smiley face. It's enough.",
            "mild_success": "A squiggle that might be a name or a teapot.",
            "mild_failure": "The napkin blows away.",
            "failure": "It's clearly offended and takes its stamps with it.",
            "critical_failure": "The reply is all capital letters about oat milk, and the whole shop reads it.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
    ],
}
