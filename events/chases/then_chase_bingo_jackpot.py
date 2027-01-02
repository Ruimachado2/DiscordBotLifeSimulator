# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_chase_bingo_jackpot [chases/after_chase_bingo_jackpot.py]: buy_a_round_of_teas on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_chase_bingo_jackpot, when "buy_a_round_of_teas" went badly.

EVENT = {
    "id": "then_chase_bingo_jackpot",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_chase_bingo_jackpot",
        "option": "buy_a_round_of_teas",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "In Charge of the Tea",
    "description": "Your **round of teas for the bingo club** did not go to plan. Doris has decided that you'll make it up to them by making the tea every Thursday, and has handed you an enormous brown teapot.",
    "options": [
        {
            "label": "Learn every order",
            "description": "Thirty cups. No notes.",
            "critical_success": "You get all thirty right. Doris cannot speak, then gives you her lucky bingo pen and a share of the raffle.",
            "success": "Perfect cups all round. The grudge is over.",
            "mild_success": "Twenty-eight right. They'll allow it.",
            "mild_failure": "You give the sweet one to the wrong person.",
            "failure": "You forget the milk altogether.",
            "critical_failure": "You pour into a handbag.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Bring home baking too",
            "description": "Win them through their stomachs.",
            "critical_success": "Your sponge is so light that they make you a member for life. Doris asks for the recipe quietly.",
            "success": "Crumbs everywhere, smiles everywhere.",
            "mild_success": "The sponge sinks but tastes fine.",
            "mild_failure": "Somebody has an allergy to your cherries.",
            "failure": "The cake is raw in the middle.",
            "critical_failure": "Doris finds a hair and holds it up to the whole room.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Give back the teapot",
            "key": "resign_the_pot",
            "description": "Politely, and with both hands.",
            "critical_success": "Doris respects your honesty so much that she lets you play free.",
            "success": "She takes it back with a nod.",
            "mild_success": "One last round, then you're free.",
            "mild_failure": "She won't take it.",
            "failure": "The lid falls off as you hand it over.",
            "critical_failure": "You drop the old family teapot and have to buy a new one.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "money_lost": {"critical_failure": -160},
        },
    ],
}
