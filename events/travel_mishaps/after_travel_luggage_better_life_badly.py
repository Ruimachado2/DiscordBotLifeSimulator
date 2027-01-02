# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_luggage_better_life [travel_mishaps/luggage_better_life.py]: send_it_a_heartfelt_message on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows travel_luggage_better_life, when "send_it_a_heartfelt_message" went badly.

EVENT = {
    "id": "after_travel_luggage_better_life_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_luggage_better_life",
        "option": "send_it_a_heartfelt_message",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The New Suitcase",
    "description": "Your suitcase clearly isn't coming home because of your message. The airline has sent **a replacement**: a small, nervous case that has never been anywhere.\n\nIt stands in the hall, waiting to see if you like it.",
    "options": [
        {
            "label": "Make it welcome",
            "description": "It's not its fault.",
            "critical_success": "It blossoms. Inside its lining you find a fat envelope of airline compensation, with your name on.",
            "success": "It wheels after you contentedly. You're over the other one.",
            "mild_success": "It's a nice case, though it never leaves you alone.",
            "mild_failure": "You call it by the old one's name.",
            "failure": "It's so keen that it runs over your foot.",
            "critical_failure": "It weeps through its zip all night, and your socks are ruined.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+L"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Post photos together",
            "description": "Show the other one what it's missing.",
            "critical_success": "Your picture at the launderette goes round the world. Sponsors pay, and the old case is very jealous.",
            "success": "A lovely set of photos. You're having a great time.",
            "mild_success": "A few likes, one from a rucksack.",
            "mild_failure": "The old case posts a laughing face.",
            "failure": "The new case is camera shy and falls down the steps.",
            "critical_failure": "The two cases become friends and go off together.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-M", "stress": "+S"},
            "checks": {"social": 1},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Claim for everything",
            "key": "claim_for_the_lot",
            "description": "Fill in the airline's forms.",
            "critical_success": "Your claim is so thorough that they pay for everything, jumper included, twice over.",
            "success": "A decent cheque arrives. New clothes at last.",
            "mild_success": "A voucher for half a sock and some actual money.",
            "mild_failure": "Form 8 is missing, and was in the suitcase.",
            "failure": "They say the case is clearly safe and well, as it's online.",
            "critical_failure": "They charge you for the yacht party.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+S"},
            "money_lost": {"critical_failure": -240},
        },
    ],
}
