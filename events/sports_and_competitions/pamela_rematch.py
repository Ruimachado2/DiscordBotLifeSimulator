# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_tiddlywinks_nationals [sports_and_competitions/tiddlywinks_nationals.py]: flick_with_confidence, psych_out_pamela on a win (in 6 to 16 days)
# --- End of story links ---

EVENT = {
    "id": "sport_pamela_rematch",
    "title": "Pamela Has Not Blinked Since",
    "description": "The retired vicar you knocked out of the tiddlywinks, Pamela, is at the door with a small felt mat rolled under her arm. 'I have been thinking about that match,' she says. 'Every night.'\n\nShe still hasn't blinked.",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "followup_only": True,
    "after": [
        {
            "event": "sport_tiddlywinks_nationals",
            "option": "flick_with_confidence",
            "outcome": "win",
            "in_days": [6, 16],
        },
        {
            "event": "sport_tiddlywinks_nationals",
            "option": "psych_out_pamela",
            "outcome": "win",
            "in_days": [6, 16],
        },
    ],
    "options": [
        {
            "label": "Play her on the kitchen table",
            "description": "Move the fruit bowl. This is serious.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S", "stress": "+XS"},
            "critical_failure": "She wins seven games running and blesses your table on the way out.",
            "failure": "She has clearly practised nothing else. You're beaten soundly.",
            "mild_failure": "One counter off. She doesn't show off about it, which is worse.",
            "mild_success": "You only just win again. She writes something in a small book.",
            "success": "You win again. Pamela nods slowly and asks for a biscuit.",
            "critical_success": "You win so beautifully that she blinks. You both pretend not to notice.",
        },
        {
            "label": "Ask her to coach you",
            "description": "Whatever she's got, it's mostly in the thumb.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "intelligence": "+S"},
            "failure_effects": {"social": "-S"},
            "critical_failure": "Her first lesson is patience. It lasts until four in the morning.",
            "failure": "She says your thumb cannot be taught.",
            "mild_failure": "She explains the grip for an hour and you still have it upside down.",
            "mild_success": "A useful lesson and two pots of tea.",
            "success": "She shares her secrets. They are mostly about breathing.",
            "critical_success": "She names you her successor and hands you the felt mat.",
        },
        {
            "label": "Offer her the win",
            "description": "It's only tiddlywinks. Don't tell her that.",
            "key": "offer_her_the_title",
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"social": "-S"},
            "critical_failure": "She is so offended that she talks about you in church on Sunday, without saying your name.",
            "failure": "'Offered,' says Pamela, as if it were a dead fish.",
            "mild_failure": "She refuses and stays for two hours explaining why.",
            "mild_success": "She takes it, under protest, and seems lighter.",
            "success": "She accepts with tears in her unblinking eyes.",
            "critical_success": "She accepts, sleeps properly for the first time in weeks and sends you a fruit cake.",
        },
    ],
}
