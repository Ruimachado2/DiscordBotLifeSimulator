# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_goose_refereed_rugby [sports_and_competitions/goose_refereed_rugby.py]: play_on_the_wing_and_stay_out_of_it on a loss (in 2 to 8 days)
# May book:
#   then_sport_goose_refereed_rugby [sports_and_competitions/then_sport_goose_refereed_rugby.py]: resign_from_rugby_on_the_spot on a win (in 2 to 8 days)
# --- End of story links ---

# Follows sport_goose_refereed_rugby, when "play_on_the_wing_and_stay_out_of_it" went badly.

EVENT = {
    "id": "after_sport_goose_refereed_rugby",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sport_goose_refereed_rugby",
        "option": "play_on_the_wing_and_stay_out_of_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Disciplinary Honk",
    "description": "Your afternoon of rugby with a goose as referee **ended very badly**. Now there is a hearing about your behaviour, in a shed, and the goose is in charge, tin whistle and all.",
    "options": [
        {
            "label": "Plead your case with bread",
            "description": "Call it a snack, not a bribe.",
            "critical_success": "The goose eats, considers and clears your name with a mighty honk. The club buys you a pint and refunds your subs with extra.",
            "success": "Case dismissed over a crust.",
            "mild_success": "You're banned for half as long, for half a loaf.",
            "mild_failure": "The goose eats the bread and continues the hearing.",
            "failure": "It was the wrong bread.",
            "critical_failure": "It is declared bribery, and you are fined.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"critical_success": {"geese": "+1"}, "critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Learn the goose's rulebook",
            "description": "There isn't one. Make notes anyway.",
            "critical_success": "You argue the case in fluent honk, and the goose is so impressed that it bows.",
            "success": "You make a sound point and are let off.",
            "mild_success": "You are let off for a tiny reason that nobody understands.",
            "mild_failure": "Your honk is flat.",
            "failure": "You accidentally confess in honk.",
            "critical_failure": "You insult its mother in honk and are chased out of the shed.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"health": -15},
            "checks": {"intelligence": 1},
            "standing": {"critical_success": {"geese": "+1"}, "critical_failure": {"geese": "-2"}},
        },
        {
            "label": "Resign from rugby on the spot",
            "description": "Hand in your borrowed socks.",
            "critical_success": "You resign with such grace that the team gives you a farewell hamper.",
            "success": "A clean break and dry feet.",
            "mild_success": "They accept, but you must wash the socks.",
            "mild_failure": "The goose refuses your resignation.",
            "failure": "The team is still one player short, so you are not allowed to leave.",
            "critical_failure": "You are banned for leaving, billed for the socks and escorted by honking.",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
