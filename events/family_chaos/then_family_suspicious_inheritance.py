# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_family_suspicious_inheritance [family_chaos/after_family_suspicious_inheritance.py]: put_the_kettle_on_for_all on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_family_suspicious_inheritance, when "put_the_kettle_on_for_all" went well.

EVENT = {
    "id": "then_family_suspicious_inheritance",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_family_suspicious_inheritance",
        "option": "put_the_kettle_on_for_all",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Tea on the Other Side",
    "description": "You gave that **queue of ghosts** their tea, and ghosts remember a good host. A card has appeared in the teapot, asking you to their own tea party, at midnight, in the church hall. Bring yourself. Cups are provided.",
    "options": [
        {
            "label": "Go to the party",
            "description": "Dress nicely and take biscuits.",
            "critical_success": "You are the guest of honour. An old ghost teaches you a card trick nobody has seen for three hundred years.",
            "success": "A gentle, candlelit evening with excellent gossip.",
            "mild_success": "Lovely company, although the cups go straight through your fingers.",
            "mild_failure": "Everyone talks about people who died in 1704. You nod.",
            "failure": "You sit on a ghost by accident and are never quite forgiven.",
            "critical_failure": "You ask how one of them died. The party ends and you walk home chilled to the bone.",
            "effects": {"happiness": "+M", "social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Send a tin of shortbread",
            "description": "Be polite from a distance.",
            "critical_success": "The tin comes back full of old coins and a note saying 'best shortbread this century'.",
            "success": "A thank-you note appears on your pillow. It smells of biscuits.",
            "mild_success": "The tin comes back half empty, which is odd, for ghosts.",
            "mild_failure": "They send it back. They say it is too much of the present day.",
            "failure": "The shortbread goes soft the moment it gets there.",
            "critical_failure": "The tin returns at three in the morning, clanging, and keeps returning.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Ask them to stop inviting you",
            "description": "Draw a line, kindly.",
            "critical_success": "They understand completely and leave a small blessing on your kettle, which now boils twice as fast.",
            "success": "A polite reply arrives. Your nights are your own.",
            "mild_success": "They agree, except for birthdays.",
            "mild_failure": "They agree, and then hold the party outside your window.",
            "failure": "They read it as shyness and send a second invitation.",
            "critical_failure": "They are wounded. Every cup in the house turns cold in your hand all week.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
    ],
}
