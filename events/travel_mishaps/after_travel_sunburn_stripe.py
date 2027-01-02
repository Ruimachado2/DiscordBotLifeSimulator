# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_sunburn_stripe [travel_mishaps/sunburn_stripe.py]: embrace_the_look on a loss (in 2 to 8 days)
# May book:
#   then_travel_sunburn_stripe [travel_mishaps/then_travel_sunburn_stripe.py]: sell_owl_merchandise on a win (in 2 to 8 days)
# --- End of story links ---

# Follows travel_sunburn_stripe, when "embrace_the_look" went badly.

EVENT = {
    "id": "after_travel_sunburn_stripe",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_sunburn_stripe",
        "option": "embrace_the_look",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Owl Face Lives On",
    "description": "**You embraced your sunburn owl face, and it was not received the way you hoped.** The tan has faded, but the picture hasn't: it has just popped up again, with a caption.",
    "options": [
        {
            "label": "Laugh loudest",
            "description": "Make the joke your own.",
            "critical_success": "You add a better caption than any of theirs and become much loved for it.",
            "success": "You join in, and it stops stinging.",
            "mild_success": "You laugh, a bit too hard.",
            "mild_failure": "Your caption makes no sense to anyone.",
            "failure": "The nickname sticks because you answered to it.",
            "critical_failure": "Your reply is screenshotted next to the original, forever.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Ask for it to be taken down",
            "description": "Enough is enough.",
            "critical_success": "It vanishes at once, with a kind apology and a much nicer picture of you.",
            "success": "It comes down.",
            "mild_success": "It comes down, but someone has saved it.",
            "mild_failure": "They say it's too funny to remove.",
            "failure": "Asking makes everyone go and look.",
            "critical_failure": "It's now printed on a tea towel.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
        {
            "label": "Sell owl merchandise",
            "description": "Own it completely.",
            "critical_success": "Owl mugs fly off the table and you make a tidy sum.",
            "success": "A small, happy trade in badges.",
            "mild_success": "You sell three, two to yourself.",
            "mild_failure": "The owl on the mugs looks more like a potato.",
            "failure": "Nobody buys a single owl from you.",
            "critical_failure": "You order five hundred mugs and have them all to drink from.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": -170},
        },
    ],
}
