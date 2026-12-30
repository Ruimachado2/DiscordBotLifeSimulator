# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rel_suitcase_tetris [relationships/suitcase_tetris.py]: sit_on_the_lid_together on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows rel_suitcase_tetris, when "sit_on_the_lid_together" went badly.

EVENT = {
    "id": "after_rel_suitcase_tetris",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "rel_suitcase_tetris",
        "option": "sit_on_the_lid_together",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Zip Remembers",
    "description": "**The suitcase you sat on** has never been the same. The zip now opens by itself at odd moments, and this morning it presented a single sock to the post lady.",
    "options": [
        {
            "label": "Take it to the luggage man",
            "description": "He has a stall and a very small hammer.",
            "critical_success": "He mends it beautifully and finds a forgotten banknote in the lining.",
            "success": "A new zip, a fair price and a lollipop.",
            "mild_success": "It's mended, though it now only opens clockwise.",
            "mild_failure": "He charges you for looking, then for looking again.",
            "failure": "He sits on it himself. That's another zip.",
            "critical_failure": "It bursts on his stall and takes out three other suitcases.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-L",
            },
        },
        {
            "label": "Mend it yourself",
            "description": "A needle, a fork and optimism.",
            "critical_success": "Your repair is so fine that people bring you their trousers, with payment.",
            "success": "It holds! You're insufferable about it all day.",
            "mild_success": "It holds if nobody looks at it.",
            "mild_failure": "You sew your sleeve into the zip.",
            "failure": "The zip bites.",
            "critical_failure": "You sew the suitcase to the carpet with a sock trapped inside for ever.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Let it have its freedom",
            "description": "Some luggage wants to be open.",
            "critical_success": "It becomes a splendid coffee table and everyone admires your taste.",
            "success": "It makes a perfectly good bed for spare jumpers.",
            "mild_success": "It gapes in the corner, contentedly.",
            "mild_failure": "It snaps shut on your toe in the night.",
            "failure": "It follows the draught into the hall and trips you up.",
            "critical_failure": "It flings every sock you own out of the window onto the neighbours' washing.",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
