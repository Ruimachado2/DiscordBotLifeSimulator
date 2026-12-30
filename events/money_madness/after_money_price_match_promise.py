# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_price_match_promise [money_madness/price_match_promise.py]: make_a_scene on a win (in 2 to 8 days)
# May book:
#   then_money_price_match_promise [money_madness/then_money_price_match_promise.py]: shout_on_his_behalf on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows money_price_match_promise, when "make_a_scene" went well.

EVENT = {
    "id": "after_money_price_match_promise",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_price_match_promise",
        "option": "make_a_scene",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The People's Champion",
    "description": "Word has spread that you **shouted a shop into matching a price**. A man with a kettle and a haunted look is waiting on your doorstep. He needs you.",
    "options": [
        {
            "label": "Shout on his behalf",
            "description": "Once more unto the counter.",
            "critical_success": "The shop folds in seconds, and he insists on giving you a cut.",
            "success": "You win him his money and he buys you a bun.",
            "mild_success": "You get him half, at full volume.",
            "mild_failure": "Your voice gives out halfway through.",
            "failure": "It turns out he never had a receipt.",
            "critical_failure": "You are both marched out, and his kettle is dropped, so you owe him a kettle.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Coach him to do it himself",
            "description": "Chest out. Receipt up. Again!",
            "critical_success": "He is magnificent. The manager applauds, and you have found your calling for the afternoon.",
            "success": "He gets his money back and walks taller.",
            "mild_success": "He manages a firm cough, and it works, a bit.",
            "mild_failure": "He apologises to the till.",
            "failure": "He shouts at you by mistake.",
            "critical_failure": "He becomes unstoppable and practises outside your window every morning.",
            "effects": {"social": "+M", "intelligence": "+XS"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Retire from public shouting",
            "description": "Your throat has given enough.",
            "critical_success": "You make him a cup of tea instead, with his kettle, and have a lovely, quiet hour.",
            "success": "He understands and goes with dignity.",
            "mild_success": "He sighs, but goes.",
            "mild_failure": "He sits on your step for some while.",
            "failure": "He calls you 'a fallen hero', loudly.",
            "critical_failure": "He makes a scene on your doorstep, using everything he learned from you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
