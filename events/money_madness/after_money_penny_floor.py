# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_penny_floor [money_madness/penny_floor.py]: persuade_the_manager on a win (in 2 to 8 days)
# May book:
#   then_money_penny_floor [money_madness/then_money_penny_floor.py]: negotiate_for_him on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows money_penny_floor, when "persuade_the_manager" went well.

EVENT = {
    "id": "after_money_penny_floor",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_penny_floor",
        "option": "persuade_the_manager",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Friend at the Bank",
    "description": "You talked the bank manager into **giving you a helping of his penny floor**. Now he wants you back: other customers keep asking, and he says you have a gift for negotiation.",
    "options": [
        {
            "label": "Negotiate for him",
            "description": "Stand on the pennies and hold the line.",
            "critical_success": "You send forty hopefuls away smiling, and he pays you handsomely.",
            "success": "You do a fine morning's work and are paid in notes, not coins.",
            "mild_success": "You do well, though he pays you partly in pennies.",
            "mild_failure": "A small woman negotiates you into a corner.",
            "failure": "You give away the doormat by mistake.",
            "critical_failure": "You give away the whole floor, and he bills you for the lino.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+M", "mild_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Ask for a second helping",
            "description": "You did it once.",
            "critical_success": "He cannot say no to you. A whole tile comes up, heaving with coppers.",
            "success": "Another jar of pennies joins the first.",
            "mild_success": "A modest scoop, and a firm look.",
            "mild_failure": "He offers you a single penny, slightly bent.",
            "failure": "He has been practising, and talks you into a savings leaflet.",
            "critical_failure": "He talks you into buying your own pennies back at a markup.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Decline and wish him well",
            "description": "Quit while you're a legend.",
            "critical_success": "He is so relieved that he names the corner tile after you, and you feel splendid.",
            "success": "You part as friends.",
            "mild_success": "You part as acquaintances with a free pen.",
            "mild_failure": "He follows you out, asking for tips.",
            "failure": "He thinks you've gone to a rival bank and takes it hard.",
            "critical_failure": "You leave with such dignity that you skid on a loose penny.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
