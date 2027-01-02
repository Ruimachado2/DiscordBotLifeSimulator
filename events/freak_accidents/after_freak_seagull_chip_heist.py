# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_seagull_chip_heist [freak_accidents/seagull_chip_heist.py]: offer_it_a_trade on a win (in 2 to 8 days)
# May book:
#   then_freak_seagull_chip_heist [freak_accidents/then_freak_seagull_chip_heist.py]: trade_for_the_lot on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_seagull_chip_heist, when "offer_it_a_trade" went well.

EVENT = {
    "id": "after_freak_seagull_chip_heist",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_seagull_chip_heist",
        "option": "offer_it_a_trade",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Gull Does Business",
    "description": "The giant gull **did a trade with you over those chips** and considers you a partner. It has landed again with a bag of goods: a flip-flop, a set of keys and somebody's wig.",
    "options": [
        {
            "label": "Trade for the lot",
            "description": "Sausage rolls at the ready.",
            "critical_success": "Under the wig is a shiny coin and an antique brooch. You have done very well.",
            "success": "A fair swap. The flip-flop is nearly your size.",
            "mild_success": "You get the flip-flop. Only the flip-flop.",
            "mild_failure": "You pay three sausage rolls for a wig that smells of fish.",
            "failure": "The gull takes the food and keeps the bag.",
            "critical_failure": "The owner of the wig sees you holding it and there is a scene.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Hand the things in",
            "description": "They belong to people.",
            "critical_success": "The keys belong to a very rich and very grateful man, who tips you well.",
            "success": "Three happy owners and a warm feeling.",
            "mild_success": "The wig is claimed. The flip-flop lives on in lost property.",
            "mild_failure": "The gull is offended and follows you to the desk.",
            "failure": "The gull snatches the keys back and you must climb for them.",
            "critical_failure": "You are asked to explain exactly how you got a wig.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "End the partnership",
            "description": "Gulls are trouble.",
            "critical_success": "It gives you a solemn nod and the flip-flop as a parting gift.",
            "success": "It shrugs and flaps off to find another partner.",
            "mild_success": "It goes, but keeps an eye on your lunch.",
            "mild_failure": "It screams about contracts.",
            "failure": "It takes your lunch as its goodbye payment.",
            "critical_failure": "It tells the others, and you eat indoors for a week.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
