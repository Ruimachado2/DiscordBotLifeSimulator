# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_spoiler_stranger [time_travel/time_spoiler_stranger.py]: hear_him_out on a win (in 2 to 8 days)
# --- End of story links ---

# Follows time_spoiler_stranger, when "hear_him_out" went well.

EVENT = {
    "id": "after_time_spoiler_stranger",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_spoiler_stranger",
        "option": "hear_him_out",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Only One Who Knows",
    "description": "Thanks to **the stranger from next Thursday**, you know how the murder mystery ends. Nobody else in town does. Tonight the pub is running a sweepstake on it.",
    "options": [
        {
            "label": "Enter the sweepstake",
            "description": "It's not cheating if he insisted.",
            "critical_success": "You win all the money and nobody suspects a thing. You act surprised, brilliantly.",
            "success": "You win a decent share and look modest.",
            "mild_success": "You split it three ways with some lucky guessers.",
            "mild_failure": "You bet on the wrong show entirely.",
            "failure": "Your knowing grin gets you disqualified.",
            "critical_failure": "They work out you know, and you buy a round for the whole pub.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 20},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+S"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": -90},
        },
        {
            "label": "Keep it to yourself",
            "description": "A noble silence.",
            "critical_success": "Your restraint is so heroic that the landlord gives you free crisps all night.",
            "success": "You keep quiet and enjoy everyone's wild theories.",
            "mild_success": "You only give away a bit, with your eyebrows.",
            "mild_failure": "It's agony. You chew a beer mat.",
            "failure": "It slips out during the adverts.",
            "critical_failure": "You stand up in your sleep and announce it to the whole silent pub.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"health": 1},
            "conduct": "kind",
        },
        {
            "label": "Sell hints",
            "description": "Small ones, at small prices.",
            "critical_success": "Your cryptic clues are a sensation and people pay to hear more.",
            "success": "You do good business just by raising your eyebrows.",
            "mild_success": "You sell one hint, to someone who doesn't understand it.",
            "mild_failure": "You're asked for a refund on a riddle.",
            "failure": "Your best hint gives the whole thing away for free.",
            "critical_failure": "The entire pub turns on you and makes you pay to leave.",
            "effects": {"money": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
