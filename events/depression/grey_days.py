# The Grey Days

EVENT = {
    "id": "depression",
    "conditions": {"flags": ["depressed"]},
    "weight": 2,
    "title": "The Grey Days",
    "description": (
        "For weeks now, everything has felt heavy. You struggle to "
        "get out of bed, things you used to love feel pointless, "
        "and you've stopped answering messages.\n\n"
        "Something has to change."
    ),
    "options": [
        {
            "label": "See a therapist",
            "description": "Get professional help. It isn't cheap.",
            "critical_success": "You get on well with your therapist from the first session. For the first time in months, you notice the sun and enjoy it.",
            "success": "Talking to someone helps. Slowly, you start to feel better.",
            "mild_success": "Therapy helps, slowly. Some weeks are better than others, but you definitely feel less low.",
            "mild_failure": "Your first therapist isn't right for you, and finding another takes time. You haven't given up, though.",
            "failure": "The first sessions are hard and you're not sure it's working yet.",
            "critical_failure": "You get the session time wrong three weeks running and spend each hour in the waiting room with a 2009 gardening magazine.",
            "conditions": {"money": {"min": 15}},
            "checks": {"money": 1},
            "effects": {"happiness": "+XL", "stress": "-L", "money": "-S"},
            "sets": {"personality": {"cheerful": "+1"}, "gloom": "-6"},
            "failure_effects": {"happiness": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "gp_waiting_room",
                                "option": "tell_the_doctor_everything",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've already told a doctor everything, so this time you don't have to start from the beginning. Slowly, you start to feel better.",
                    "mild_success": "It's the second time you've told your story, and it's a bit easier.",
                    "failure": "Going back over everything you told the doctor is hard, and you're not sure it's working yet.",
                }
            ],
        },
        {
            "label": "Open up to a friend",
            "description": "Let someone close know what you're going through.",
            "critical_success": "Your friend listens, really understands, and turns up the next day with soup and a terrible film. You feel truly understood.",
            "success": "Your friend listens without judging. You feel much less alone.",
            "mild_success": "Your friend listens, though they keep suggesting yoga. It still helps to have said it out loud.",
            "mild_failure": "Your friend means well but changes the subject too quickly. You're glad you tried, but you feel a bit alone again.",
            "failure": "The conversation is awkward and you feel misunderstood.",
            "critical_failure": "Just as you finally open up, your friend's phone rings. They answer it. It's about car insurance.",
            "conditions": {"social": {"min": 30}},
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S", "stress": "-S"},
            "sets": {"gloom": "-3"},
            "failure_effects": {"happiness": "-XS"},
        },
        {
            "label": "Start a daily routine",
            "description": "Walks, regular sleep, small goals.",
            "critical_success": "The routine works. Morning walks, early nights, small goals done. One day you notice you're humming.",
            "success": "Small successes add up. You start to feel like yourself again.",
            "mild_success": "The routine mostly sticks. You skip the walks on rainy days, but you're sleeping better.",
            "mild_failure": "You keep up the early nights, but after a week you stop doing the walks and the goals.",
            "failure": "You manage a few days, then the routine falls apart.",
            "critical_failure": "Your routine is so ambitious it includes a 5 a.m. ice bath. You last one morning and spend the week in bed with a cold.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+M", "health": "+M", "stress": "-S"},
            "sets": {"gloom": "-3"},
            "failure_effects": {"happiness": "-XS"},
        },
        {
            "label": "Push through alone",
            "description": "Carry on quietly and hope it passes.",
            "critical_success": "It takes time, but one morning you feel better, and it lasts. You're tougher than you knew.",
            "success": "It takes time, but the worst of it eventually passes.",
            "mild_success": "The worst passes, slowly, but you realise you might not want to go through it alone next time.",
            "mild_failure": "Some days are better, most aren't. You manage, but only just.",
            "failure": "Keeping it all inside only makes everything feel worse.",
            "critical_failure": "You keep it all inside until it bursts out in the supermarket. You cry in front of the reduced-price yoghurts.",
            "checks": {"stress": -1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+S", "social": "-S", "stress": "+S"},
            "failure_sets": {"gloom": "+2"},
        },
    ],
}
