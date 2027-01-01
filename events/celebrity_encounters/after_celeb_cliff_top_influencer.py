# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_cliff_top_influencer [celebrity_encounters/cliff_top_influencer.py]: tell_her_to_come_away_from_the_edge on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_cliff_top_influencer, when "tell_her_to_come_away_from_the_edge" went badly.

EVENT = {
    "id": "after_celeb_cliff_top_influencer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_cliff_top_influencer",
        "option": "tell_her_to_come_away_from_the_edge",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "Vibe Killer, the Candle",
    "description": "Warning Twinkle Bramblewick off that cliff edge left you looking daft in front of her followers. Now she's launched a new scented candle called **'Vibe Killer'**, and there's a drawing of your face on the jar.",
    "options": [
        {
            "label": "Demand a share",
            "description": "It's your face.",
            "critical_success": "Her manager pays up at once, and the candle sells so well that your share keeps rolling in. You're properly quids in.",
            "success": "You get a cut of every jar. Who's daft now?",
            "mild_success": "You get a crate of candles in place of money.",
            "mild_failure": "She films you asking.",
            "failure": "Her manager bills you for the publicity.",
            "critical_failure": "You sign something that says she owns your eyebrows.",
            "critical_success_effects": {"money": 500},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Lean into it",
            "description": "Become the Vibe Killer.",
            "critical_success": "You're a sensation: the one sensible person online. A safety charity pays you to kill more vibes.",
            "success": "People love your deadpan warnings. You're oddly popular.",
            "mild_success": "You get twelve followers, all careful people.",
            "mild_failure": "Your first video is filmed with your thumb over the lens.",
            "failure": "You warn somebody about a puddle and are mocked for a day.",
            "critical_failure": "You trip over your own safety sign, live.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Turn your phone off",
            "description": "Go somewhere with no signal and no cliffs.",
            "critical_success": "A week of pure peace. By the time you look, everyone's moved on to a man who married a lamp.",
            "success": "Blissful quiet. You remember what your own thoughts sound like.",
            "mild_success": "You only peek nine times.",
            "mild_failure": "Someone brings a candle round to show you.",
            "failure": "The shopkeeper calls you Vibe Killer to your face.",
            "critical_failure": "Every window on the seafront has a candle burning in it.",
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
