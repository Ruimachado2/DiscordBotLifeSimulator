# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   goose_lodger_bills [goose_lodger/bills.py]: send_everything_back on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows goose_lodger_bills, when "send_everything_back" went badly.

EVENT = {
    "id": "after_goose_lodger_bills",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["goose_lodger"],
    },
    "after": {
        "event": "goose_lodger_bills",
        "option": "send_everything_back",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Too Many Goose Things",
    "description": "Sending the goose's shopping back did not go to plan, and you're still tripping over **fancy goose things** you never wanted. The hall is mostly seed. There's a car boot sale on Sunday.",
    "options": [
        {
            "label": "Sell the lot",
            "description": "One person's goose rubbish...",
            "critical_success": "A man who loves pigeons buys everything and pays extra to have it gone today.",
            "success": "Most of it sells. You can see your floor.",
            "mild_success": "You sell half and carry half home.",
            "mild_failure": "You swap it for someone else's junk, which is now yours.",
            "failure": "It rains. Wet seed swells.",
            "critical_failure": "A goose arrives, recognises the goods and makes a scene that ends with your table in pieces.",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Give it to the geese in the park",
            "description": "Turn it into goodwill",
            "critical_success": "The park geese hold a short ceremony in your honour. Word of your generosity spreads.",
            "success": "They accept it with dignity.",
            "mild_success": "They take the seed and leave you the rest.",
            "mild_failure": "They want to know what's wrong with it.",
            "failure": "They assume it's an apology and ask what you did.",
            "critical_failure": "They decide it's charity, which is an insult. You are chased round the bandstand.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Build a shelf and keep it",
            "description": "Make peace with the clutter",
            "critical_success": "The shelving is a triumph. Your hall looks like a smart country shop.",
            "success": "Everything fits, more or less.",
            "mild_success": "It fits if you go through the door sideways.",
            "mild_failure": "The shelf leans.",
            "failure": "The shelf falls down in the night.",
            "critical_failure": "The shelf brings down the coat hooks and a vase with it.",
            "effects": {"stress": "-S", "fitness": "+XS"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
