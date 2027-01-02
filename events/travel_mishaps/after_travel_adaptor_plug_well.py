# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_adaptor_plug [travel_mishaps/adaptor_plug.py]: borrow_someone_else_s_charger on a win (in 2 to 8 days)
# --- End of story links ---

# Follows travel_adaptor_plug, when "borrow_someone_else_s_charger" went well.

EVENT = {
    "id": "after_travel_adaptor_plug_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_adaptor_plug",
        "option": "borrow_someone_else_s_charger",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Passing the Charger On",
    "description": "Someone once rescued your dying phone with **a borrowed charger**. Today a frantic person in the bus shelter is waving a phone at one per cent and looking straight at your bag.\n\nYour charger is in there. It's the only one you've got.",
    "options": [
        {
            "label": "Lend it gladly",
            "description": "Kindness goes round.",
            "critical_success": "The message they needed to send was a huge one, and they insist on rewarding you handsomely.",
            "success": "They're hugely grateful, and you feel splendid.",
            "mild_success": "They give it back eventually, a bit sticky.",
            "mild_failure": "They get on the bus with it, waving, and it's posted back a week later, bent.",
            "failure": "Your own phone dies and you miss something good.",
            "critical_failure": "They vanish with the charger, and you buy a new one.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Rent it out",
            "description": "Ten minutes, small fee.",
            "critical_success": "A whole coach party turns up with flat phones. You do a roaring trade.",
            "success": "You're very busy and make good money for standing still.",
            "mild_success": "You get a few coins and a mint.",
            "mild_failure": "They say they'll manage without, and complain loudly about you.",
            "failure": "The queue at the shelter lets you know what they think.",
            "critical_failure": "Your charger breaks with a fizz, and the customer wants a refund and more.",
            "effects": {"money": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Help them another way",
            "description": "Ask what they needed to do.",
            "critical_success": "You solve it without any phone at all, and end up chatting through three buses. A true friend.",
            "success": "You point them the right way and save the day.",
            "mild_success": "You help a bit, and they find a socket.",
            "mild_failure": "Your directions send them to the wrong end of town.",
            "failure": "They only wanted to finish a game, and you've missed your bus.",
            "critical_failure": "It turns into a very, very long story about their ex.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
    ],
}
