# The Group Chat Incident

EVENT = {
    "id": "friend_group_chat",
    "conditions": {"flags": ["best_friend"]},
    "title": "The Group Chat Incident",
    "description": (
        "You meant to send a message about your best friend's terrible "
        "new haircut to your sibling. You sent it to the group chat. The "
        "group chat your best friend is in.\n\n"
        "The message has been read. By everyone. The three little dots "
        "are appearing and disappearing."
    ),
    "options": [
        {
            "label": "Claim you were hacked",
            "description": "It wasn't you. It was cyber criminals.",
            "success": "Your friend believes you. Somehow. They change their password in solidarity.",
            "failure": "Hackers don't usually call a haircut 'a crime against hedges'. Your friend knows your style.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M", "happiness": "-M"},
            "failure_sets": {"flags": ["-best_friend"]}
        },
        {
            "label": "Apologise in person",
            "description": "Bring snacks. Many snacks.",
            "success": "They laugh it off and admit the haircut was a mistake. You both get matching bad haircuts as a peace treaty.",
            "failure": "They accept the snacks but not the apology. Things are frosty for a while.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+S", "stress": "-S", "money": "-XS"}
        },
        {
            "label": "Double down",
            "description": "It IS a terrible haircut.",
            "success": "The group chat agrees with you. Even your friend. They laugh, re-book the hairdresser and send you the bill.",
            "failure": "The group chat turns on you. Your friend leaves it and starts a new one without you.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S", "money": "-XS"},
            "failure_effects": {"social": "-L", "happiness": "-M"},
            "failure_sets": {"flags": ["-best_friend"]}
        },
        {
            "label": "Throw your phone in a lake",
            "description": "No phone, no problem.",
            "success": "A week of peace. By the time you buy a new phone, everyone's moved on to a new drama.",
            "failure": "Your friend sees you do it, assumes it's grief, and is genuinely touched. You're still out a phone.",
            "checks": {"stress": -1},
            "effects": {"money": "-M", "stress": "-L"}
        }
    ]
}
