# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_raffle_cruise [travel_mishaps/raffle_cruise.py]: give_the_ticket_away on a win (in 2 to 8 days)
# --- End of story links ---

# Follows travel_raffle_cruise, when "give_the_ticket_away" went well.

EVENT = {
    "id": "after_travel_raffle_cruise",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_raffle_cruise",
        "option": "give_the_ticket_away",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Wish You Were Here",
    "description": "A postcard of a buffet lands on your doormat. It's from **the person who got your raffle ticket**, aboard the SS Second Helping. They're very happy. They'd love to know if you could post them a pickled onion.",
    "options": [
        {
            "label": "Send a whole jar",
            "description": "A proper parcel.",
            "critical_success": "Back comes a hamper of cruise delicacies and an envelope of spending money they can't spend.",
            "success": "You get a lovely reply and a tiny paper umbrella.",
            "mild_success": "The jar arrives. The lid, they say, was tricky.",
            "mild_failure": "The postage is astonishing.",
            "failure": "The jar leaks all over the post office counter.",
            "critical_failure": "The parcel comes back stamped 'NO SUCH SHORE', much larger, and full of trifle you must pay tax on.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Ask when they're coming home",
            "description": "Somebody should.",
            "critical_success": "They reply with a long, warm letter about everything but that, and a voucher for a very fine dinner ashore.",
            "success": "They send a kind card about the weather and the puddings.",
            "mild_success": "The reply mentions dessert eleven times.",
            "mild_failure": "The next card is all menu.",
            "failure": "The card is returned with the question neatly snipped out.",
            "critical_failure": "A man in a white jacket calls to ask, gently, if you'd like to come and see for yourself. You hide.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Pin it up and enjoy it",
            "description": "A holiday by post.",
            "critical_success": "You gaze at it daily and feel as rested as if you'd been.",
            "success": "It makes the kitchen much brighter.",
            "mild_success": "It's nice, though it makes you a bit hungry.",
            "mild_failure": "You eat far too many biscuits looking at it.",
            "failure": "The picture seems to get closer. You take it down, hungry.",
            "critical_failure": "You raid the cupboards at midnight and eat a week's food in front of it.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
