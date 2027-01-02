# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_rules_lawyer [friends/rules_lawyer.py]: let_them_win on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows friend_rules_lawyer, when "let_them_win" went badly.

EVENT = {
    "id": "after_friend_rules_lawyer_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_rules_lawyer",
        "option": "let_them_win",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Present for You",
    "description": "Letting your rules-loving friend win did not go the way you meant it to. A parcel has arrived from them: a new game, a ninety-page rulebook and a note saying **'So you can give me a real challenge.'**",
    "options": [
        {
            "label": "Study every page",
            "description": "Become the thing you fear.",
            "critical_success": "You quote a rule they missed. They go quiet, then very happy, and you win fairly.",
            "success": "You give them a splendid close game.",
            "mild_success": "You lose, but respectably.",
            "mild_failure": "You learn the rules for the wrong edition.",
            "failure": "You fall asleep on page eleven.",
            "critical_failure": "You read it all night, muddle the lot and are corrected for three hours.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Invent house rules",
            "description": "Make up new rules before they can stop you.",
            "critical_success": "Your rules are so much fun that they write them down and name them after you.",
            "success": "Everyone laughs and the game is over in an hour.",
            "mild_success": "They allow one of your rules.",
            "mild_failure": "They want the ruling in writing.",
            "failure": "You contradict yourself on turn two.",
            "critical_failure": "They hold a serious court to judge you and the game goes on top of the wardrobe for good.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
            "conduct": "shifty",
        },
        {
            "label": "Say you let them win",
            "description": "Tell the truth at last.",
            "critical_success": "They're touched, admit they've been a pain and suggest a walk instead.",
            "success": "A short silence, then a real laugh.",
            "mild_success": "They take it fairly well.",
            "mild_failure": "They insist you didn't and want to prove it.",
            "failure": "They're hurt and read you the rules of friendship.",
            "critical_failure": "They cry, you cry, and the game is played anyway, twice.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S", "stress": 15},
            "conduct": "honest",
        },
    ],
}
