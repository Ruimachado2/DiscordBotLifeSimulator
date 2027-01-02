# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_invent_negotiating_alarm_clock [inventions/after_invent_negotiating_alarm_clock.py]: negotiate_with_the_kettle on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_invent_negotiating_alarm_clock, when "negotiate_with_the_kettle" went well.

EVENT = {
    "id": "then_invent_negotiating_alarm_clock",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_invent_negotiating_alarm_clock",
        "option": "negotiate_with_the_kettle",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Toaster Wants a Word",
    "description": "You made a deal with the kettle. The toaster has clearly been listening, and has left **a crumb-covered note** asking for the same deal and a bit more.",
    "options": [
        {
            "label": "Offer equal terms",
            "description": "Fair is fair",
            "critical_success": "The toaster is deeply moved, and breakfast is perfect from that morning on.",
            "success": "A fair deal, sealed with two golden slices.",
            "mild_success": "Agreed, though it wants Sundays off.",
            "mild_failure": "It wants whatever the kettle got, plus jam.",
            "failure": "The kettle finds out and calls it unfair.",
            "critical_failure": "It fires a slice into your eye and blows the fuse.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Hold a kitchen meeting",
            "key": "hold_a_kitchen_summit",
            "description": "Everyone round the table",
            "critical_success": "A lasting peace treaty. The appliances run so sweetly that your bills drop.",
            "success": "All sides leave reasonably content.",
            "mild_success": "You agree on the date of the next meeting.",
            "mild_failure": "The fridge refuses to be friendly with anyone.",
            "failure": "The clock talks and talks so that nothing gets decided.",
            "critical_failure": "They all walk out, and you buy sandwiches all week.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"appliances": "+1"},
                "critical_failure": {"appliances": "-1"},
            },
        },
        {
            "label": "Eat cereal instead",
            "description": "Go around the problem",
            "critical_success": "It's so delicious and peaceful that you wonder why you ever bothered, and you feel great.",
            "success": "A calm breakfast with no talks at all.",
            "mild_success": "The milk is nearly fine.",
            "mild_failure": "The toaster watches you the whole time.",
            "failure": "The bowl slides mysteriously off the worktop.",
            "critical_failure": "The toaster sets off the smoke alarm with nothing in it.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-XS"},
            "standing": {"critical_failure": {"appliances": "-1"}},
        },
    ],
}
