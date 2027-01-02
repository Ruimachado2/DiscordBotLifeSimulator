# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_market_stall [geese/market_stall.py]: haggle_for_the_lucky_dip on a win (in 2 to 8 days)
# May book:
#   then_geese_market_stall [geese/then_geese_market_stall.py]: say_you_ve_never_seen_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows geese_market_stall, when "haggle_for_the_lucky_dip" went well.

EVENT = {
    "id": "after_geese_market_stall",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_market_stall",
        "option": "haggle_for_the_lucky_dip",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Theirs, Definitely",
    "description": "You argued about prices at the goose stall and came away with money from the box marked 'YOURS, POSSIBLY'. A man at your door says **one of those coins is his**, definitely.",
    "options": [
        {
            "label": "Hand it over",
            "description": "It's only a coin.",
            "critical_success": "It was his grandfather's lucky coin. He is overjoyed and insists on rewarding you.",
            "success": "He's delighted and you feel warm all day.",
            "mild_success": "He thanks you, though he says it used to be shinier.",
            "mild_failure": "It's the wrong coin, but he keeps it anyway.",
            "failure": "He then asks about the others, one by one.",
            "critical_failure": "He tells the geese you admitted to having his property, and they are on your step by teatime.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "standing": {"critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Take it up with the stallholder",
            "description": "A sale is a sale.",
            "critical_success": "The stallholder backs you so firmly that the man apologises and buys you lunch.",
            "success": "The stallholder confirms the sale with one look, and that is that.",
            "mild_success": "It's settled: you keep the coin and he gets to see it on Sundays.",
            "mild_failure": "The stallholder does not do receipts, and says so for an hour.",
            "failure": "The stallholder charges you both a consultation fee.",
            "critical_failure": "The stallholder sides with him and fines you for bringing trouble to the stall.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
            "standing": {"critical_success": {"geese": "+1"}, "critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Say you've never seen it",
            "description": "Look blank.",
            "critical_success": "He believes you completely, says sorry and gives you a banknote for your trouble.",
            "success": "He shrugs and goes. The coin is yours.",
            "mild_success": "He goes, but looks back at your pocket.",
            "mild_failure": "The coin falls out as you say it.",
            "failure": "He goes and gets a photo of himself with it.",
            "critical_failure": "A goose who saw the sale speaks up, and everyone in the street makes you feel ashamed.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_failure": {"geese": "-1", "neighbours": "-1"}},
        },
    ],
}
