# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   school_dodgeball_final [school/dodgeball_final.py]: face_mr_brackley_head_on (in 60 to 120 days)
# --- End of story links ---

# Mr Brackley Wants a Rematch
# Follows the school dodgeball final, years later.

EVENT = {
    "id": "school_brackley_rematch",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": {
        "event": "school_dodgeball_final",
        "option": "face_mr_brackley_head_on",
        "outcome": "any",
        "in_days": [60, 120],
    },
    "title": "Mr Brackley Wants a Rematch",
    "description": "A letter arrives on lined paper. Mr Brackley has retired from teaching PE, but not from the dodgeball final.\n\nHe has thought about that afternoon every single day since. He has enclosed a headband, in your size.",
    "options": [
        {
            "label": "Put on the headband",
            "description": "One last final. Car park, Saturday.",
            "critical_success": "You catch his first throw one-handed. Mr Brackley weeps, takes off his headband and says he can finally take up gardening.",
            "success": "A long, noble rally, and you win by one. He shakes your hand and doesn't let go for some time.",
            "mild_success": "It's a draw when you both need a sit down. He writes next year's match in his diary.",
            "mild_failure": "He has not stopped training. You are out in nine seconds and he is very gracious about it for an hour.",
            "failure": "A ball to the face. He drives you home with a bag of frozen peas on your nose.",
            "critical_failure": "He throws the one he has been saving since you left school. You are later found in a hedge, still holding the headband.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S", "social": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Offer him a cup of tea instead",
            "description": "Find out why it still matters.",
            "critical_success": "It turns out yours was the only class that ever turned up to face him. You talk until dark, and he leaves lighter.",
            "success": "Tea, biscuits and every story from the staff room, including why the geography teacher really left.",
            "mild_success": "A pleasant hour. He keeps one hand on a ball the whole time, just in case.",
            "mild_failure": "He drinks the tea in silence and asks if that was a no.",
            "failure": "He says it's just a trick to gain time, and throws a biscuit at you.",
            "critical_failure": "He sees it as surrender and tells the whole village, with a poster.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-M"},
        },
        {
            "label": "Post the headband back",
            "description": "Some finals are over.",
            "critical_success": "He returns it with a note: 'Respect.' You feel oddly proud of yourself.",
            "success": "He takes it well, and challenges the vicar instead.",
            "mild_success": "A short, hurt postcard, then silence.",
            "mild_failure": "He comes round to check it was you who posted it.",
            "failure": "He waits by your bins with a soft ball. Every Tuesday, for a month.",
            "critical_failure": "He posts back one hundred headbands. The postman holds you responsible.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
