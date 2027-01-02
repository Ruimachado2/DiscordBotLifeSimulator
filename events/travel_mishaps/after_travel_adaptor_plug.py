# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_adaptor_plug [travel_mishaps/adaptor_plug.py]: borrow_someone_else_s_charger on a loss (in 2 to 8 days)
# May book:
#   then_travel_adaptor_plug [travel_mishaps/then_travel_adaptor_plug.py]: tell_them_the_whole_truth on a win (in 2 to 8 days)
# --- End of story links ---

# Follows travel_adaptor_plug, when "borrow_someone_else_s_charger" went badly.

EVENT = {
    "id": "after_travel_adaptor_plug",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_adaptor_plug",
        "option": "borrow_someone_else_s_charger",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Note From the Hotel",
    "description": "**Your night-time hunt for a borrowed charger went badly**, and the hotel has not forgotten. An envelope arrives: a comment card from reception, asking you to describe 'the corridor incident'.",
    "options": [
        {
            "label": "Tell them the whole truth",
            "description": "Battery and all.",
            "critical_success": "They laugh so much that they send you a voucher and a proper adaptor.",
            "success": "A kind reply arrives, with an apology about the socket.",
            "mild_success": "They accept it, though they ask why it was so late.",
            "mild_failure": "Your account runs to four pages and sounds worse for it.",
            "failure": "They forward it to everyone who was on that floor.",
            "critical_failure": "It is framed behind reception as a warning to guests.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
        {
            "label": "Blame the socket",
            "description": "It was the wrong shape.",
            "critical_success": "The hotel fits new sockets, names them after you and sends money off your next stay.",
            "success": "They agree you're right about the socket.",
            "mild_success": "They accept the socket, not the knocking.",
            "mild_failure": "They enclose a diagram of the socket, working.",
            "failure": "They send a bill for disturbed guests.",
            "critical_failure": "An electrician testifies against you, at length.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Buy every adaptor there is",
            "key": "buy_every_adaptor_going",
            "description": "Never again.",
            "critical_success": "You find a splendid one for every socket on earth, and feel invincible.",
            "success": "Your bag now rattles. You're ready for anything.",
            "mild_success": "You've got them all, except the one from the hotel.",
            "mild_failure": "You buy five of the same one.",
            "failure": "The bargain ones smoke gently on the table.",
            "critical_failure": "You buy so many that you're stopped on suspicion of being a shop.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
    ],
}
