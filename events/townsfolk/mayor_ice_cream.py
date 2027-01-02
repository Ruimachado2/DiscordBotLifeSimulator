# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   town_mayor_expenses [townsfolk/mayor_expenses.py]: take_them_to_the_paper on a win (in 6 to 14 days)
# --- End of story links ---

# The sacked mayor turns up again.

EVENT = {
    "id": "town_odell_ice_cream",
    "followup_only": True,
    "once": True,
    "after": {
        "event": "town_mayor_expenses",
        "option": "take_them_to_the_paper",
        "outcome": "win",
        "in_days": [6, 14],
    },
    "conditions": {"flags": ["new_mayor"]},
    "title": "The Ice Cream Cart",
    "description": "There's a new ice cream cart by the sea. The man in the paper hat is **Odell, who used to be mayor**. He has seen you. He still wears a small chain, made of ring pulls.",
    "options": [
        {
            "label": "Buy one and be nice",
            "description": "He's had a bad month.",
            "critical_success": "He cries into the sauce and tells you where the council keeps its spare bunting money.",
            "success": "He gives you a double flake and very nearly a smile.",
            "mild_success": "He serves you in silence, but it's a fair scoop.",
            "mild_failure": "He gives you the broken cone.",
            "failure": "It's mostly freezer burn.",
            "critical_failure": "He puts something in the raspberry sauce. It was chilli.",
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Point at the hat",
            "description": "You can't help it.",
            "critical_success": "The whole front laughs, and then so does Odell, and he hands out free lollies.",
            "success": "It's a good line. It goes round the town.",
            "mild_success": "He pretends not to hear.",
            "mild_failure": "He has a better line back.",
            "failure": "The queue takes his side.",
            "critical_failure": "He chases you along the front with the scoop, and he's quick.",
            "checks": {"social": 1},
            "conduct": "selfish",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"social": "-M"},
            "critical_failure_effects": {"stress": 25},
        },
        {
            "label": "Walk past",
            "description": "Eyes on the sea.",
            "critical_success": "You find a fiver by the railings, out of his sight.",
            "success": "You make it past.",
            "mild_success": "He calls your name once.",
            "mild_failure": "He calls your name all the way to the pier.",
            "failure": "You walk into his sign.",
            "critical_failure": "You walk into the cart, tip into the freezer and the lid shuts. The whole thing rolls down the slipway and sails off, chimes playing.",
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "deadly": "Rolled into the sea inside an ice cream cart",
        },
    ],
}
