# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_rules_lawyer [friends/rules_lawyer.py]: let_them_win on a win (in 2 to 8 days)
# May book:
#   then_friend_rules_lawyer [friends/then_friend_rules_lawyer.py]: deny_everything on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows friend_rules_lawyer, when "let_them_win" went well.

EVENT = {
    "id": "after_friend_rules_lawyer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_rules_lawyer",
        "option": "let_them_win",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Suspicious Champion",
    "description": "You let your friend, the one who loves the rules, win at the farming game. They have since gone over every move, and now they want to know: **did you let them win?**",
    "options": [
        {
            "label": "Deny everything",
            "description": "They won fair and square.",
            "critical_success": "You deny it so well that they frame the score sheet and name a turnip after you.",
            "success": "They believe you and glow with pride.",
            "mild_success": "They believe you, mostly. They'd still like to see your cards.",
            "mild_failure": "Your eyebrow gives you away. They want a rematch.",
            "failure": "They produce a diagram of your suspicious moves and you have no answer.",
            "critical_failure": "They declare the game void and demand it is replayed from the first turn, tonight.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Confess",
            "description": "Honesty, with biscuits.",
            "critical_success": "They are so touched that anyone would do something kind for them that they stop quoting page numbers.",
            "success": "They laugh, a real laugh, and admit they can be a lot.",
            "mild_success": "They forgive you, after a short talk about sporting conduct.",
            "mild_failure": "They go very quiet and tidy the pieces away one at a time.",
            "failure": "They say it is against the rules to lose on purpose, and they can show you the page.",
            "critical_failure": "They feel the whole evening was a lie and leave without their rulebook, which is unheard of.",
            "effects": {"happiness": "+S", "social": "+M"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "honest",
        },
        {
            "label": "Challenge them for real",
            "description": "No mercy this time.",
            "critical_success": "You beat them outright and they have never been happier to meet an equal.",
            "success": "You win cleanly. They shake your hand and ask for tips.",
            "mild_success": "A close finish, decided by one sheep. Both of you feel it was fair.",
            "mild_failure": "You try your hardest and lose anyway, which answers their question the wrong way.",
            "failure": "You are badly beaten. They now think you let them win twice.",
            "critical_failure": "You knock over the board at the key moment and they check the back of the rulebook for your punishment.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
    ],
}
