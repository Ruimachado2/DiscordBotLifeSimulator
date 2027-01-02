# Behind the Wheel

EVENT = {
    "id": "behind_the_wheel",
    "stages": ["teen", "young_adult"],
    "conditions": {"experiences": ["-driving"]},
    # Likelier than most: options elsewhere need a driver.
    "weight": 18,
    "title": "Behind the Wheel",
    "description": (
        "You're finally old enough to learn to drive. Freedom is "
        "within reach: no more begging for lifts or waiting for the "
        "last bus home.\n\n"
        "How do you want to learn?"
    ),
    "options": [
        {
            "label": "Pay for proper lessons",
            "sets": {"experiences": ["driving"]},
            "description": "A professional instructor. Not cheap.",
            "critical_success": "You pass without a single mistake. The examiner asks how you learned to park like that and takes notes.",
            "success": "You pass your test on the first try!",
            "mild_success": "You pass, just. The examiner writes 'enthusiastic' on the form and underlines it twice.",
            "mild_failure": "You fail on just one small mistake: signalling left while turning right. The instructor books you in again, at full price.",
            "failure": "You fail the test for rolling through a stop sign.",
            "critical_failure": "You fail before leaving the test centre by reversing into the examiner's own car. Your instructor stops returning your calls.",
            "conditions": {"money": {"min": 15}},
            "checks": {"intelligence": 1, "money": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "intelligence": "+S", "money": "-S"},
        },
        {
            "label": "Let a parent teach you",
            "sets": {"experiences": ["driving"]},
            "description": "Free, but stressful for everyone.",
            "critical_success": "Your parent stays calm, you drive like a pro, and the two of you sing along to the radio. Nobody can quite believe it.",
            "success": "After a few shouting matches, you get the hang of it.",
            "mild_success": "You learn to drive, but your parent now grips the door handle whenever you're near a car, even a parked one.",
            "mild_failure": "You hit a rubbish bin on the first lesson. Your parent decides you'll practise 'next year, maybe'.",
            "failure": "You scrape the family car against a pillar. Nobody speaks at dinner.",
            "critical_failure": "You reverse the family car into the family greenhouse. The tomatoes are lost. Lessons are cancelled indefinitely. You're paying for the glass.",
            "checks": {"stress": -1, "social": 1},
            "effects": {"happiness": "+S", "social": "+XS", "stress": "+S"},
            "money_lost": {"critical_failure": -150},
            "critical_failure_effects": {"stress": 20},
        },
        {
            "label": "Teach yourself in a car park",
            "sets": {"experiences": ["driving"]},
            "description": "How hard can it be?",
            "critical_success": "Within a week you can parallel park and reverse round a trolley at speed. The security guard applauds.",
            "success": "You become a surprisingly confident driver.",
            "mild_success": "You get the hang of it, though you can only turn left. Getting anywhere takes a while.",
            "mild_failure": "You master first gear and nothing else. You do a lot of very slow laps before the security guard sends you home.",
            "failure": "You stall forty times and give up for the year.",
            "critical_failure": "You take out three trolleys, a bollard and the 'Drive Carefully' sign. You're banned from the supermarket for life.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+S", "intelligence": "+XS", "stress": "-XS"},
            "failure_sets": {"personality": {"daring": "-1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_trolley_derby",
                                "option": "race_it_straight_down_the_hill",
                            }
                        ]
                    },
                    "success": "Anything is easy after steering a trolley down Gallows Hill. You become a surprisingly confident driver.",
                    "mild_success": "You drive well, though you keep leaning into the bends as if you're still in a trolley.",
                    "failure": "You stall forty times. The trolley with the wobbly wheel watches from the trolley park. You give up for the year.",
                }
            ],
            "critical_failure_effects": {"social": -25, "stress": 25},
        },
        {
            "label": "Don't bother",
            "description": "Buses are fine. And cheaper.",
            "critical_success": "You save a fortune, get fit cycling everywhere and become good friends with the night bus driver.",
            "success": "You save a small fortune on petrol and insurance.",
            "mild_success": "You save some money, but the bus timetable now rules your entire social life.",
            "mild_failure": "You miss the last bus home and have to walk. It's only three miles, and it's only drizzling.",
            "failure": "Every weekend you're stuck waiting for someone to give you a lift.",
            "critical_failure": "You miss the last bus and the night bus. A friend's parent collects you in a dressing gown and lectures you all the way home.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "+XS", "stress": "-XS"},
        },
    ],
}
