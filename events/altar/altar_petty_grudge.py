# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_altar_petty_grudge [altar/after_altar_petty_grudge.py]: ignore_it_all on a loss (in 2 to 8 days)
# --- End of story links ---

# Grizelda when her favour is low (faction "goddess", standing -4 or less).

EVENT = {
    "id": "altar_petty_grudge",
    "title": "Grizelda Hasn't Forgotten",
    "description": (
        "Your shoelaces untie themselves. All of them. At once. Your tea goes cold the "
        "second you pour it. Every traffic light on the way to town turns red as you "
        "reach it.\n\n"
        "Somewhere in the woods, a stone goddess with folded arms is having a lovely day."
    ),
    "faction": None,
    "conditions": {"rep": {"goddess": {"max": -4}}},
    "options": [
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["offered_a_pet"]},
                    "success": "The shoelaces stay tied. 'Only because someone in my garden keeps looking at the gate for you,' she says.",
                    "failure": "She sends the flowers back, chewed. You recognise the tooth marks, and have to sit down.",
                }
            ],
            "label": "Take her a peace offering",
            "description": "Flowers, chocolates and a very long card.",
            "critical_success": "She reads the whole card, sniffs, and lets the traffic lights go green. You're forgiven a bit.",
            "success": "The shoelaces stay tied. That means she's listening. She thinks a bit better of you.",
            "mild_success": "Your tea stays hot for nearly a minute. Progress.",
            "mild_failure": "She takes the chocolates and keeps the grudge.",
            "failure": "She sends the flowers back, dead.",
            "critical_failure": "She sends back the card, corrected, in red pen.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"goddess": "+3"}},
        },
        {
            "label": "Annoy her right back",
            "key": "out_petty_the_goddess",
            "description": "Velcro shoes. A flask. Go everywhere on foot.",
            "critical_success": "You win so completely that Grizelda laughs, even though she doesn't want to. You're still enemies, but you respect each other.",
            "success": "Velcro shoes, a flask, a bike. She can't get you. You feel pleased with yourself all day.",
            "mild_success": "You beat her on the shoes and the tea, but not the traffic lights.",
            "mild_failure": "She starts on your umbrellas. You didn't plan for umbrellas.",
            "failure": "She makes all your socks slightly damp. For ever, probably.",
            "critical_failure": "She moves on to pigeons. You lose.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"goddess": "+1"}},
            "failure_sets": {"rep": {"goddess": "-1"}},
        },
        {
            "label": "Shout at the sky",
            "description": "'I KNOW IT'S YOU.'",
            "critical_success": "The sky goes quiet. Then a small voice says 'sorry'. You're both a bit embarrassed.",
            "success": "It feels great. The traffic lights still hate you, but you've said your piece.",
            "mild_success": "The neighbours stare, but you feel a bit better.",
            "mild_failure": "A pigeon lands on your head in reply.",
            "failure": "It starts raining only on you.",
            "critical_failure": "A small, very careful lightning bolt sets your hat on fire, and you with it, on purpose. Grizelda says she was aiming for the hat, and doesn't say sorry.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "failure_sets": {"rep": {"goddess": "-1"}},
            "deadly": "Zapped by a very precise lightning bolt",
        },
        {
            "label": "Ignore it all",
            "description": "She wants a reaction. Don't give her one.",
            "critical_success": "You stay so calm that she gets bored and finds someone else to bother.",
            "success": "You tie your laces calmly, drink your cold tea, and wait at the lights. Very peaceful.",
            "mild_success": "You mostly manage. The cold tea gets to you a bit.",
            "mild_failure": "You lose your temper at the fifth red light.",
            "failure": "You lose your temper at the first red light.",
            "critical_failure": "You lose your temper so badly that you're late for everything all week.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Remind her you're her favourite",
            "description": "She did say. There were no witnesses, but she said.",
            "critical_success": "She goes pink, for stone. Every lace ties itself, every light turns green and your tea stays hot until Friday.",
            "success": "'Oh. So you are,' she says, and stops all her tricks.",
            "mild_success": "'On probation,' she says, but the lights ease off.",
            "mild_failure": "'You WERE,' says the voice.",
            "failure": "'Favourites don't neglect me,' she says, and does your socks as well.",
            "critical_failure": "She denies the whole thing, loudly, over the supermarket speakers.",
            "conditions": {
                "flags": ["goddess_favourite"],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "sets": {
                "rep": {
                    "goddess": "+3",
                },
            },
            "failure_sets": {
                "rep": {
                    "goddess": "-1",
                },
            },
        },
    ],
}
