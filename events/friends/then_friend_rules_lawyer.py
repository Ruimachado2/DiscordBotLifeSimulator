# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_friend_rules_lawyer [friends/after_friend_rules_lawyer.py]: deny_everything on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_friend_rules_lawyer, when "deny_everything" went badly.

EVENT = {
    "id": "then_friend_rules_lawyer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_friend_rules_lawyer",
        "option": "deny_everything",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Hearing",
    "description": "Your **denial did not convince your rules-loving friend**. They have now arranged a serious court hearing about the farming game, with a folder, a chair for witnesses and a plate of custard creams.",
    "options": [
        {
            "label": "Take the witness chair",
            "description": "Stick to your story.",
            "critical_success": "You are so sincere that they close the folder, apologise and hand you the whole plate.",
            "success": "The case is dropped because there are not enough turnips to prove it.",
            "mild_success": "Nothing is proved. They'll be keeping the folder.",
            "mild_failure": "They ask about turn seven, and you don't remember turn seven.",
            "failure": "Your story changes twice before the second biscuit.",
            "critical_failure": "You are found guilty of kindness in the first degree and sentenced to a replay.",
            "effects": {"social": "+S", "intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
            "conduct": "shifty",
        },
        {
            "label": "Come clean at last",
            "description": "Hand over the truth.",
            "critical_success": "They are so relieved to be right that they laugh until the folder falls, and all is mended.",
            "success": "They thank you, very formally, and put the kettle on.",
            "mild_success": "They forgive you after reading you one short rule.",
            "mild_failure": "They want to know why you lied the first time.",
            "failure": "They add a second folder.",
            "critical_failure": "They ban you from all games involving livestock.",
            "effects": {"stress": "-M", "social": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "conduct": "honest",
            "critical_failure_effects": {"social": -25},
        },
        {
            "label": "Ask them hard questions",
            "key": "cross_examine_them",
            "description": "Attack is the best defence.",
            "critical_success": "You find that they miscounted their own sheep. They are thrilled to meet such a mind.",
            "success": "You poke a hole in the diagram and the hearing collapses.",
            "mild_success": "You land one point and lose another.",
            "mild_failure": "They know the rules far better than you.",
            "failure": "You shout 'objection!' to something you can't object to.",
            "critical_failure": "The court is cross with you for being rude and the custard creams are taken away.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
        },
    ],
}
