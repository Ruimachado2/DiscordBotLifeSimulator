# Running on Empty

EVENT = {
    "id": "burnout",
    "conditions": {"stress": {"min": 80}},
    "weight": 4,
    "title": "Running on Empty",
    "description": (
        "You can't remember the last time you had a proper night's sleep. Your hands shake, your head hurts badly, and you shouted at someone who didn't deserve it.\n\nYour body is telling you something."
    ),
    "options": [
        {
            "label": "Take a real break",
            "description": "Cancel everything for a week.",
            "critical_success": "You rest so well that your hands stop shaking, you sleep ten hours a night and come back so calm that it worries everyone.",
            "success": "You rest properly for the first time in ages and come back recharged.",
            "mild_success": "You rest, mostly, though you check your emails 'just once' a day. It still helps.",
            "mild_failure": "You rest for two days, then spend the other five answering messages from bed.",
            "failure": "You can't stop worrying about everything you're missing.",
            "critical_failure": "Your relaxing retreat turns out to be a boot camp. You spend the week doing press-ups in the rain, worrying about work.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "Your relaxing retreat turns out to be a boot camp. You spend the week doing press-ups in the rain, worrying about everything.",
                }
            ],
            "checks": {"money": 1, "happiness": 1},
            "effects": {"stress": "-XXL", "happiness": "+M", "money": "-XS"},
            "sets": {"personality": {"driven": "-1"}},
        },
        {
            "label": "Exercise it out",
            "description": "Go for runs and hit the gym.",
            "critical_success": "You set a personal best, sleep very well and feel clearer than you have in years.",
            "success": "Moving your body clears your head. You sleep better.",
            "mild_success": "The running helps, but you're so stiff the next day that you go down the stairs sideways.",
            "mild_failure": "You pull a muscle on the first run and spend the week limping: a bit less stressed and a lot more sore.",
            "failure": "You push too hard and end up sore and injured.",
            "critical_failure": "You fall off the treadmill, take out the rowing machine and land in the smoothie bar. Two weeks on crutches.",
            "checks": {"health": 1},
            "effects": {"stress": "-L", "health": "+M"},
            "critical_success_sets": {"flags": ["mood_pumped"]},
        },
        {
            "label": "Spend time with friends",
            "description": "Laugh, talk, forget about it for a while.",
            "critical_success": "You laugh until you cry, eat too much pizza and remember exactly why you love these people. You sleep for twelve hours.",
            "success": "A night of laughing with friends reminds you what matters.",
            "mild_success": "You have a good night, but nod off during the best story. Your friends draw a moustache on you.",
            "mild_failure": "You manage an hour, then say sorry and leave. Your friends are understanding, which somehow makes it worse.",
            "failure": "You're too drained to enjoy it and leave early.",
            "critical_failure": "You fall asleep at the table and wake up alone, as the staff are stacking the chairs around you.",
            "conditions": {"social": {"min": 30}},
            "checks": {"social": 1},
            "effects": {"stress": "-L", "happiness": "+M", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} turns up with chips, takes your phone off you and talks nonsense until midnight. You remember what matters.",
                    "mild_success": "{friend} does most of the talking. That's about all you can manage, and it's enough.",
                    "failure": "You're too drained for company, even {friend}'s. You leave early and they text to check you got in.",
                }
            ],
        },
        {
            "label": "Keep going",
            "key": "power_through",
            "description": "Coffee and willpower. It'll be fine.",
            "critical_success": "You finish everything early, the busy time is over, and your boss gives you a bonus and the rest of the week off.",
            "success": "Somehow, you get through the busy time.",
            "mild_success": "You make it through, though you now flinch whenever anyone says 'quick question'.",
            "mild_failure": "You nearly make it, then faint at your desk on the last day. A colleague wakes you and marches you to the doctor. The grey feeling follows you home.",
            "failure": "You collapse from exhaustion and end up seeing a doctor. Afterwards everything feels grey, and it stays grey for a while.",
            "critical_failure": "You collapse onto the photocopier, which copies your face four hundred times. You spend a week in hospital on a drip, staring at the ceiling and feeling nothing at all.",
            "performance_lost": {"critical_failure": "-M", "mild_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "You collapse in the library and knock over every shelf. You spend a week in hospital on a drip, staring at the ceiling and feeling nothing at all.",
                    "mild_failure": "You nearly make it, then faint at the kitchen table on the last day. A neighbour wakes you and marches you to the doctor. The grey feeling follows you home.",
                    "critical_success": "You finish everything early, the busy time is over, and a surprise refund arrives, so you take the rest of the week off.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "burnout", "option": "power_through", "outcome": "win"}
                        ]
                    },
                    "success": "Somehow, you get through the busy time. Again. You know exactly which day your legs will stop working, and you avoid it.",
                    "mild_success": "You only just get through, the same way as last time. That isn't a plan.",
                },
                {
                    "conditions": {"happened": [{"event": "burnout", "option": "power_through"}]},
                    "failure": "You have been here before, and you said never again. You collapse, and end up in front of a doctor who does not look surprised.",
                },
            ],
            "checks": {"health": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+S", "intelligence": "+XS", "health": "-M", "stress": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Worked themselves to death. Somebody sent a fruit basket",
            "failure_sets": {"gloom": "+2"},
        },
        {
            "label": "Let {friend} take over for a day",
            "description": "You've been told to lie down.",
            "critical_failure": "{friend} tries to do your whole week and breaks most of it. You spend the evening apologising for them.",
            "failure": "{friend} rings you with a question every ten minutes. You may as well have done it yourself.",
            "mild_failure": "{friend} manages half. You spend the other half worrying about which half.",
            "mild_success": "{friend} stops anyone bothering you until teatime. You nap.",
            "success": "{friend} answers your messages in your name, politely. You sleep for eleven hours and nothing goes wrong.",
            "critical_success": "{friend} turns out to be better at your life than you are, hands it back tidied and won't take a penny.",
            "conditions": {"flags": ["best_friend"]},
            "checks": {"social": 1},
            "effects": {"stress": "-L", "health": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
