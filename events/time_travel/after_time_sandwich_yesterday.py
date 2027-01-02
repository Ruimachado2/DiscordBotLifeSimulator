# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_sandwich_yesterday [time_travel/time_sandwich_yesterday.py]: send_it_back on a win (in 2 to 8 days)
# --- End of story links ---

# Follows time_sandwich_yesterday, when "send_it_back" went well.

EVENT = {
    "id": "after_time_sandwich_yesterday",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_sandwich_yesterday",
        "option": "send_it_back",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Return of Post",
    "description": "Yesterday was clearly pleased with **the sandwich you sent back**. A lunch box has appeared on your table, still warm, labelled 'WITH THANKS, FROM SOME OTHER DAY'.",
    "options": [
        {
            "label": "Open it and tuck in",
            "description": "Don't question a free lunch.",
            "critical_success": "It's the finest meal you've ever eaten, from a birthday you haven't had yet.",
            "success": "A very good pie from a very good Thursday.",
            "mild_success": "It's soup from a drizzly Monday. Comforting enough.",
            "mild_failure": "It's a salad from a January when you were trying.",
            "failure": "It's the leftovers of a meal you're going to regret.",
            "critical_failure": "It's a prawn from two weeks ago. The prawn has gone very bad.",
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "critical_failure_effects": {"health": -35},
        },
        {
            "label": "Send back something better",
            "description": "Start a chain of kindness across the week.",
            "critical_success": "Parcels fly back and forth all week, and one has a winning raffle ticket in it.",
            "success": "You send a slice of cake and get a lovely note.",
            "mild_success": "You send a biscuit and get half back.",
            "mild_failure": "It goes to the wrong day. Somebody else is delighted.",
            "failure": "It arrives squashed, and yesterday writes to say so.",
            "critical_failure": "You send so much that you have nothing to eat on any day at all.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Open a sandwich business",
            "description": "Stock that restocks itself.",
            "critical_success": "Customers love your sandwiches that have already been enjoyed, and you sell lots.",
            "success": "You sell the lot before it can go back.",
            "mild_success": "You make a little, between disappearances.",
            "mild_failure": "Half your stock returns to last week.",
            "failure": "Customers complain of bite marks.",
            "critical_failure": "Every sandwich you ever sold comes back at once, wanting refunds.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": 20},
            "conduct": "shifty",
            "money_lost": {"failure": "-S", "critical_failure": -200},
        },
    ],
}
