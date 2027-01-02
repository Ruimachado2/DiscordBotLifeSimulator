# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hench_clumsy [henchperson/hench_clumsy.py]: wrap_them_in_bubble_wrap on a win (in 2 to 8 days)
# --- End of story links ---

# Follows hench_clumsy, when "wrap_them_in_bubble_wrap" went well.

EVENT = {
    "id": "after_hench_clumsy",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "hench_clumsy",
        "option": "wrap_them_in_bubble_wrap",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["has_henchperson"]},
    "title": "The Bubble Wrap Man from the Council",
    "description": "Wrapping your henchperson in bubble wrap did some good, and word reached the town hall. A council officer wants your advice on **wrapping the high street bollards**, which people keep walking into.",
    "options": [
        {
            "label": "Wrap the whole high street",
            "description": "Bollards, posts, the lot",
            "critical_success": "Not one bruised shin all week. The council pays you a handsome fee and gives you a certificate.",
            "success": "The bollards are padded and you're paid for it.",
            "mild_success": "It works, though the popping goes on all night.",
            "mild_failure": "You run out halfway down. One bollard looks very left out.",
            "failure": "It rains, and each bollard becomes a small aquarium.",
            "critical_failure": "A gust unwraps the lot onto the mayor's car.",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "money_gained": {"mild_success": "+XS"},
            "standing": {
                "critical_success": {"council": "+2"},
                "success": {"council": "+1"},
                "critical_failure": {"council": "-2"},
            },
        },
        {
            "label": "Suggest people look up",
            "description": "The cheap option",
            "critical_success": "Your leaflet 'Look Where You're Going, Little Bracing' becomes an official council rule.",
            "success": "The officer writes it down, delighted to save money.",
            "mild_success": "He likes it, and wraps one bollard just in case.",
            "mild_failure": "He walks into a bollard while you're explaining.",
            "failure": "He calls it unhelpful in the minutes.",
            "critical_failure": "Your demonstration of looking up ends with you over a bollard.",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "standing": {
                "critical_success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Ask to be paid for advice first",
            "key": "ask_for_a_consultancy_fee_first",
            "description": "Expertise isn't free",
            "critical_success": "They pay for a big study to see if it can work. You do it from your armchair.",
            "success": "A small fee for a short chat.",
            "mild_success": "They pay in parking vouchers and a modest cheque.",
            "mild_failure": "They send you a form to claim the fee, which needs another form.",
            "failure": "The officer closes his folder and leaves.",
            "critical_failure": "You're billed for wasting council time.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "selfish",
            "money_gained": {"mild_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"failure": {"council": "-1"}, "critical_failure": {"council": "-1"}},
        },
    ],
}
