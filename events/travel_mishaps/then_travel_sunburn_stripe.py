# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_travel_sunburn_stripe [travel_mishaps/after_travel_sunburn_stripe.py]: sell_owl_merchandise on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_travel_sunburn_stripe, when "sell_owl_merchandise" went well.

EVENT = {
    "id": "then_travel_sunburn_stripe",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_travel_sunburn_stripe",
        "option": "sell_owl_merchandise",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Friend of the Owls",
    "description": "**Your owl face merchandise found buyers**, and one of them runs the owl sanctuary. She'd like you to be the face of their open day. The face, specifically.",
    "options": [
        {
            "label": "Do the open day",
            "description": "Paint the rings back on",
            "critical_success": "Children queue for photos, the sanctuary has its best day ever and they cut you into the takings.",
            "success": "You hoot, you pose, you're adored.",
            "mild_success": "A decent turnout. An owl looks at you critically.",
            "mild_failure": "The paint runs and you're more badger.",
            "failure": "A real owl takes against the competition.",
            "critical_failure": "An owl sits on your head for the whole afternoon and won't be moved.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Donate your stock",
            "description": "All for the owls",
            "critical_success": "The owl lady is so touched that she lets you name an egg and hold a very small, very soft owl.",
            "success": "The sanctuary shop is well stocked and grateful.",
            "mild_success": "They take the badges, not the rest.",
            "mild_failure": "The owls aren't impressed.",
            "failure": "The box splits in the car park.",
            "critical_failure": "The mugs are unpacked in front of a camera and you're called owl-obsessed.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Learn about owls",
            "description": "If you're going to be one",
            "critical_success": "You know so much by the end that they ask you to give the talk, and you're superb.",
            "success": "A lovely quiet morning with a barn owl.",
            "mild_success": "You learn they're not as wise as advertised.",
            "mild_failure": "You're handed the bucket of owl pellets.",
            "failure": "You do your impression and frighten a chick.",
            "critical_failure": "You leave the big door open and spend all day apologising to a hedge full of owls.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
    ],
}
