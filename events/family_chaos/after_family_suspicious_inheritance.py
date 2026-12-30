# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_suspicious_inheritance [family_chaos/suspicious_inheritance.py]: just_make_him_a_cup_of_tea on a win (in 2 to 8 days)
# May book:
#   then_family_suspicious_inheritance [family_chaos/then_family_suspicious_inheritance.py]: put_the_kettle_on_for_all on a win (in 2 to 8 days)
# --- End of story links ---

# Follows family_suspicious_inheritance, when "just_make_him_a_cup_of_tea" went well.

EVENT = {
    "id": "after_family_suspicious_inheritance",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "family_suspicious_inheritance",
        "option": "just_make_him_a_cup_of_tea",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Queue for the Kettle",
    "description": "Your tea went down so well with the man in the cape, who said he was your dead great-uncle, that he told his friends. There is now a **queue of polite ghosts** at your door.",
    "options": [
        {
            "label": "Put the kettle on for all",
            "description": "Open for tea.",
            "critical_success": "Every ghost leaves weeping with joy, and one presses an old silver coin into your hand.",
            "success": "A lovely long afternoon of tea and very old gossip.",
            "mild_success": "You run low on milk, but most go away content.",
            "mild_failure": "One asks for coffee and it causes a scene.",
            "failure": "The cups keep passing through their hands and onto the floor.",
            "critical_failure": "A thousand-year-old ghost finds the decaf. The howling lasts all night and cracks the teapot.",
            "effects": {"happiness": "+M", "social": "+M", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Charge at the door",
            "description": "Nothing in life is free. Or after it.",
            "critical_success": "They pay in real money, gladly, and ask to book for next week.",
            "success": "The ghosts pay up and the tea flows.",
            "mild_success": "Half pay in coins from a country that no longer exists.",
            "mild_failure": "They pay in chills. You wear two jumpers.",
            "failure": "The ghosts call it a disgrace and moan through the letterbox.",
            "critical_failure": "They haunt the kettle until it gives up, and you have to buy another.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Hang a 'closed' sign",
            "description": "Enough is enough.",
            "critical_success": "They bow, drift away and leave a thank-you card that smells of biscuits.",
            "success": "They read the sign and politely go.",
            "mild_success": "Most go. One waits, very quietly.",
            "mild_failure": "Ghosts cannot read your handwriting.",
            "failure": "They come through the wall instead.",
            "critical_failure": "They hold a silent protest on your sofa for three nights.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
