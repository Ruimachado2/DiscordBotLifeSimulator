# The Group Chat Incident

EVENT = {
    "id": "friend_group_chat",
    "conditions": {"flags": ["best_friend"]},
    "title": "The Group Chat Incident",
    "description": (
        "You meant to send a message about {friend}'s terrible "
        "new haircut to your little brother. You sent it to the group chat. The "
        "group chat {friend} is in.\n\n"
        "The message has been read. By everyone. The three little dots "
        "are appearing and disappearing."
    ),
    "options": [
        {
            "label": "Claim you were hacked",
            "description": "It wasn't you. It was cyber criminals.",
            "critical_success": "{friend} not only believes you but reports the 'hackers' to the police. A detective thanks you for your courage and gives you a small badge.",
            "success": "Your friend believes you. Somehow. They change their password too, to support you.",
            "mild_success": "{friend} believes you, mostly. They still look at your phone very suspiciously whenever you take it out.",
            "mild_failure": "{friend} notices the hacker used your favourite sign-off. They're not angry, just disappointed, and the friendship ends with a quiet return of borrowed jumpers.",
            "failure": "Hackers don't usually call a haircut 'a crime against hedges'. {friend} knows how you write, and that's the end of the friendship.",
            "critical_failure": "{friend} hires a real hacker to check, who finds every message you've ever sent about them. They read the best ones out at your birthday and never speak to you again.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M", "happiness": "-M"},
            "failure_sets": {"flags": ["-best_friend"]},
            "critical_failure_effects": {"social": -35},
        },
        {
            "label": "Apologise in person",
            "description": "Bring snacks. Many snacks.",
            "critical_success": "{friend} is so moved by the snacks that they frame your apology. The haircut grows out, and you're closer than ever.",
            "success": "They laugh it off and admit the haircut was a mistake. You both get matching bad haircuts to make peace.",
            "mild_success": "{friend} accepts the apology but keeps all the snacks. You are forgiven, but very hungry.",
            "mild_failure": "{friend} takes the snacks, then reads your message aloud again as you leave. You're still friends, technically, but they will be watching you.",
            "failure": "They accept the snacks but not the apology. Things are cold between you for a while.",
            "critical_failure": "You trip on the doorstep and fling the snacks over {friend}, who is wearing a new hat to hide the haircut. The hat is ruined. So is your week.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+S", "stress": "-S", "money": "-XS"},
        },
        {
            "label": "Say it again, louder",
            "key": "double_down",
            "description": "It IS a terrible haircut.",
            "critical_success": "The chat agrees so hard that {friend}'s next haircut is chosen by public vote. It looks brilliant. They thank you, then send you the bill anyway.",
            "success": "The group chat agrees with you. Even your friend. They laugh, re-book the hairdresser and send you the bill.",
            "mild_success": "{friend} admits you're right, then sends you the bill for a new haircut, a tip and a head massage. You were right, but expensively.",
            "mild_failure": "Half the chat agrees, half doesn't. {friend} goes quiet, and a few days later you realise you're no longer best friends. Nobody announces it.",
            "failure": "The group chat turns on you. Your friend leaves it and starts a new one without you.",
            "critical_failure": "The chat votes you out, {friend} gets 'NOT A HEDGE' tattooed on one arm and launches a podcast about the end of your friendship. It's very popular.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S", "money": "-XS"},
            "failure_effects": {"social": "-L", "happiness": "-M"},
            "failure_sets": {"flags": ["-best_friend"]},
            "critical_failure_effects": {"social": -30, "happiness": -25},
        },
        {
            "label": "Throw your phone in a lake",
            "description": "No phone, no problem.",
            "critical_success": "The phone skims seven times before sinking. Your week of silence is bliss, and by the time you buy a new one even {friend} has forgotten the haircut.",
            "success": "A week of peace. By the time you buy a new phone, everyone's moved on to a new drama.",
            "mild_success": "A week of peace, mostly. You keep checking your empty pocket every five minutes, and the new phone costs more than the old one.",
            "mild_failure": "You throw the phone, then remember your bus pass was in the case. You walk everywhere for a fortnight, and the group chat is still talking about it.",
            "failure": "Your friend sees you do it, assumes it's grief, and is genuinely touched. You're still out a phone.",
            "critical_failure": "A swan fishes the phone out and brings it back, still working. The group chat pings 312 times on the walk home, and the swan follows you.",
            "checks": {"stress": -1},
            "effects": {"money": "-M", "stress": "-L"},
        },
    ],
}
