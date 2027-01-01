# Waking Up Different
# Follow-up to A Strange Little Spider.

EVENT = {
    "id": "spider_powers",
    "sets": {"flags": ["spider_powers"]},
    "conditions": {"flags": ["spider_bitten"]},
    "weight": 2,
    "once": True,
    "title": "Waking Up Different",
    "description": (
        "You wake up stuck to the ceiling. Literally. You can sense "
        "your phone ringing before it makes a sound, and you just "
        "bent a metal spoon by accident while stirring your tea.\n\n"
        "That spider was definitely not normal."
    ),
    "options": [
        {
            "label": "Test your limits",
            "description": "Rooftops, walls, how far can you jump?",
            "critical_success": "You run up the side of a skyscraper, watch the sunrise from the top and climb down again. A window cleaner offers you a job on the spot.",
            "success": "You leap between buildings like it's nothing. This is the best day ever!",
            "mild_success": "You clear every rooftop but one, which you just about cling to by your fingertips. Brilliant fun, though your arms ache for a week.",
            "mild_failure": "You stick to a wall halfway up and can't unstick. The fire brigade gets you down an hour later, and someone films the whole thing.",
            "failure": "You misjudge a jump and land in a skip full of rubbish.",
            "critical_failure": "You attempt a triple backflip off the church roof and land in the vicar's compost heap. You smell of eggshells for a week and the vicar has questions.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"health": "+M", "happiness": "+L", "stress": "+S"},
        },
        {
            "label": "Keep it a secret",
            "description": "Act normal. Nobody can know.",
            "critical_success": "You master your powers so well you can pour tea without crushing the mug. Nobody suspects a thing and you feel like a secret agent.",
            "success": "You keep your powers under control and nobody suspects a thing.",
            "mild_success": "Nobody suspects a thing, although people have noticed that you now open jars just by looking at them sternly.",
            "mild_failure": "You shake hands with the postie and nearly take their arm off. You blame a gym habit you don't have. The post now gets left by the gate.",
            "failure": "You accidentally rip a door off its hinges in front of your neighbour.",
            "critical_failure": "You sneeze, shoot up to the supermarket ceiling and stick there for twenty minutes. Several shoppers film it. You insist it was a magic trick.",
            "checks": {"stress": -1, "intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Tell your best friend",
            "description": "You can't carry this alone.",
            "critical_success": "Your friend is so thrilled they make you a costume that same night and appoint themselves your sidekick. The secret has never been safer.",
            "success": "Your friend is amazed and swears to keep your secret forever.",
            "mild_success": "Your friend believes you and promises to keep quiet, but now winks at you in public. Loudly. Every single time.",
            "mild_failure": "Your friend thinks it's a prank. You stick to the ceiling to prove it. They still think it's a prank, just a very good one.",
            "failure": "Your friend thinks you're having a breakdown and tells your parents.",
            "critical_failure": "Your friend faints, wakes up and tells the entire group chat you've joined a cult. Your parents want to know if you're eating properly.",
            "conditions": {"social": {"min": 30}},
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} is amazed and swears to keep your secret forever, then asks if you can get things off high shelves.",
                    "failure": "{friend} thinks you're having a breakdown and tells your parents.",
                }
            ],
        },
        {
            "label": "Win money at arm wrestling",
            "description": "There's a bar downtown with a cash prize.",
            "critical_success": "You beat the champion, the champion's coach and the entire darts team. They give you the whole cash pot, a trophy and your own stool at the bar.",
            "success": "You beat the champion without breaking a sweat and walk out with the prize.",
            "mild_success": "You win, but snap the table in half. After paying for a new one there's still a bit of prize money left over.",
            "mild_failure": "You hold back so hard to avoid suspicion that a pensioner beats you. You leave with no prize and a very firm handshake.",
            "failure": "You win too easily. Someone accuses you of cheating and a fight breaks out.",
            "critical_failure": "You fling the champion clean through the window. Nobody pays out, the police are called, and you escape out the back with a bar stool stuck to your hand.",
            "checks": {"health": 1, "social": 1},
            "critical_success_effects": {"money": 300},
            "effects": {"money": "+M", "social": "+S", "stress": "+XS"},
        },
    ],
}
