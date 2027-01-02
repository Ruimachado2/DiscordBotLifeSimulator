# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_lost_glove_saga [internet_fame/lost_glove_saga.py]: return_it_to_the_real_owner on a big win (in 6 to 18 days)
# --- End of story links ---

# The Other Glove

EVENT = {
    "id": "net_the_other_glove",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "title": "The Other One Has Gone",
    "description": "The person you returned the red glove to is on the phone, very upset. They have now lost the other one. 'You're the only one who can help,' they say.",
    "followup_only": True,
    "after": {
        "event": "net_lost_glove_saga",
        "option": "return_it_to_the_real_owner",
        "outcome": "big_win",
        "in_days": [6, 18],
    },
    "options": [
        {
            "label": "Post an appeal",
            "description": "Ask the internet again.",
            "critical_success": "The whole country checks its pockets. The glove is found by teatime and a knitting company pays you to tell the story.",
            "success": "Somebody finds it in a hedge within the hour. Your legend grows.",
            "mild_success": "A glove turns up. It's nearly the right red.",
            "mild_failure": "You receive four hundred left gloves.",
            "failure": "Nobody shares it. The internet has moved on to a sock.",
            "critical_failure": "The internet decides you're stealing them one at a time.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Retrace their steps",
            "description": "Proper detective work.",
            "critical_success": "It is on their own radiator. You pretend it was a long, dangerous search, and they give you a big meal for it.",
            "success": "Found, on the number 14 bus, looking pleased with itself.",
            "mild_success": "You find it after a very long walk and in the rain.",
            "mild_failure": "You find your own glove, which you hadn't missed.",
            "failure": "You walk all day and lose a hat.",
            "critical_failure": "A goose has it on, and will not discuss it.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "fitness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Buy a matching pair",
            "description": "Nobody has to know.",
            "critical_success": "They're so pleased with the new pair they give you the old odd one as a keepsake and a cake with it.",
            "success": "A warm, happy owner who suspects nothing.",
            "mild_success": "They accept them, and count the stitches.",
            "mild_failure": "Wrong red.",
            "failure": "They spot it at once and ask if you think they're stupid.",
            "critical_failure": "The real glove turns up, and now they have three gloves and a complaint.",
            "effects": {"happiness": "+S", "money": "-XS"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
