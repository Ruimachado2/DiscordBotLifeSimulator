# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   twilight_jumble_sale [twilight/jumble_sale_own_things.py]: buy_it_all_back on a loss (in 2 to 8 days)
# May book:
#   then_twilight_jumble_sale [twilight/then_twilight_jumble_sale.py]: visit_the_buyers on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows twilight_jumble_sale, when "buy_it_all_back" went badly.

EVENT = {
    "id": "after_twilight_jumble_sale",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "twilight_jumble_sale",
        "option": "buy_it_all_back",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "senior",
    ],
    "title": "The One That Got Away",
    "description": "**You didn't manage to buy all your own things back from the jumble sale.** The ones that got away are on your mind, and the vicar mentions the stallholder kept a list of who bought what.",
    "options": [
        {
            "label": "Visit the buyers",
            "description": "Politely, with cake.",
            "critical_success": "Every one of them hands your things back over tea, and you come home with new friends as well.",
            "success": "You get a thing or two back and a lovely chat.",
            "mild_success": "They'll let you visit your things.",
            "mild_failure": "The first buyer talks for three hours and keeps the lot.",
            "failure": "They've grown very attached and close the door gently.",
            "critical_failure": "One of them has repainted it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Make new memories instead",
            "description": "Things are just things.",
            "critical_success": "You buy a ridiculous new teacup and love it more than anything you lost.",
            "success": "A new photograph goes up, and it's a good one.",
            "mild_success": "The new things are fine. They aren't yours yet.",
            "mild_failure": "The new slippers squeak.",
            "failure": "You keep reaching for what isn't there.",
            "critical_failure": "You buy something cheap and discover it used to be yours as well.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Check what else has gone",
            "description": "Who did that clearance?",
            "critical_success": "You find everything else safe, plus an old savings book you'd forgotten.",
            "success": "All present and correct. You label the cupboards.",
            "mild_success": "Only a colander is missing.",
            "mild_failure": "You empty every drawer and then can't get them shut.",
            "failure": "The house seems to have far too much empty space.",
            "critical_failure": "A second box is on the step, ready for the next sale.",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
