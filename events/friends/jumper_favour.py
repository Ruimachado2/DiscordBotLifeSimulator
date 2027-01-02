# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_borrowed_jumper [friends/borrowed_jumper.py]: buy_a_replacement on high success (in 5 to 20 days)
# --- End of story links ---

# Follows replacing a borrowed jumper with a better one.

EVENT = {
    "id": "friend_jumper_favour",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "title": "The Favour",
    "description": "Your mate is still wearing that very good jumper you bought to replace theirs. They pat it.\n\n'I said I owed you one,' they say. 'I don't like owing. So come on. What'll it be?'",
    "after": {
        "event": "friend_borrowed_jumper",
        "option": "buy_a_replacement",
        "outcome": "success",
        "in_days": [5, 20],
    },
    "options": [
        {
            "label": "Ask for help with money",
            "description": "Awkward, but they offered.",
            "critical_success": "Their cousin needs someone for a weekend job that pays ridiculously well for holding one ladder.",
            "success": "They slip you a few notes and say you are now even.",
            "mild_success": "They pay for lunch and say you are now even.",
            "mild_failure": "They go a bit quiet and ask how much, exactly.",
            "failure": "They remind you that it was only a jumper.",
            "critical_failure": "They take the jumper off, hand it back and leave in their underwear top.",
            "checks": {"social": 1},
            "effects": {"money": "+M"},
        },
        {
            "label": "Ask for a proper day out",
            "description": "Time, not things.",
            "critical_success": "They plan the best day you've had in years, ending with chips on a hill. 'We should do this more,' you both say, and then you do.",
            "success": "A long walk, a pub lunch and nothing to do. Lovely.",
            "mild_success": "It rains, but you get a good chat out of it.",
            "mild_failure": "They bring their new partner, who talks about boilers.",
            "failure": "They forget, and you wait at the bus stop in your nice shoes.",
            "critical_failure": "The day out turns out to be their cousin trying to sell you a holiday flat.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Save it for later",
            "description": "A favour in the bank.",
            "critical_success": "You write 'ONE FAVOUR' on a card and they sign it with a big swirl. Just having it makes you feel unbeatable.",
            "success": "You tuck the favour away. It's a nice thing to own.",
            "mild_success": "They say it expires at Christmas.",
            "mild_failure": "They insist on repaying you at once, with a lift you didn't need.",
            "failure": "They insist on repaying you with a haircut.",
            "critical_failure": "They insist on repaying you by lending you a jumper. It is all starting again.",
            "effects": {"stress": "-M"},
        },
    ],
}
