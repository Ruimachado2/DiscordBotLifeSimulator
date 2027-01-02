# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_price_match_promise [money_madness/price_match_promise.py]: make_a_scene on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows money_price_match_promise, when "make_a_scene" went badly.

EVENT = {
    "id": "after_money_price_match_promise_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_price_match_promise",
        "option": "make_a_scene",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Toaster Has Heard",
    "description": "You **made a scene** over six pounds, and the toaster in question saw the whole thing. It has been very quiet on your kitchen counter, and this morning it refuses to pop.",
    "options": [
        {
            "label": "Apologise to the toaster",
            "description": "It is not about the money",
            "critical_success": "It's so touched that it pops up the best toast of your life, golden and warm, every morning.",
            "success": "A sincere sorry, a gentle pop and breakfast resumes.",
            "mild_success": "It pops, but pale.",
            "mild_failure": "It pops the bread onto the floor.",
            "failure": "You mention the other shop's price while apologising.",
            "critical_failure": "It burns every slice and sets off the smoke alarm.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"appliances": "+1"},
                "success": {"appliances": "+1"},
                "critical_failure": {"appliances": "-1"},
            },
        },
        {
            "label": "Do not apologise",
            "key": "stand_firm",
            "description": "It is only a toaster",
            "critical_success": "It gives in first. You both respect each other now, and the toast is perfect.",
            "success": "By lunch it's working again. Nobody mentions it.",
            "mild_success": "It toasts only one side, to show you it is still annoyed.",
            "mild_failure": "You have bread for breakfast. Just bread.",
            "failure": "The fridge takes its side and goes warm.",
            "critical_failure": "Everything in the kitchen stops working and you have to eat out.",
            "effects": {"intelligence": "+XS", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "standing": {"failure": {"appliances": "-1"}, "critical_failure": {"appliances": "-1"}},
        },
        {
            "label": "Try a repair shop",
            "description": "A second opinion",
            "critical_success": "The repairer is so tickled by the story that she fixes it for nothing and gives you a jar of marmalade.",
            "success": "A quick tighten of something small, a fair fee and it pops beautifully.",
            "mild_success": "She says it's only sulking and charges for saying so.",
            "mild_failure": "She finds nothing wrong, and it pops to prove it.",
            "failure": "The repairer mentions they could have sold you one cheaper.",
            "critical_failure": "It refuses to leave the shop with you, and you pay for it to stay there.",
            "effects": {"happiness": "+S", "social": "+XS"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
            "standing": {"critical_failure": {"appliances": "-1"}},
        },
    ],
}
