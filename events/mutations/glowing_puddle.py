# A source of random mutations.

EVENT = {
    "id": "mutation_glowing_puddle",
    "weight": 0.15,
    "title": "The Glowing Puddle",
    "description": (
        "Behind the old chemical works there's a puddle that has been glowing a soft "
        "lime green for as long as anyone can remember. It hums. Pigeons won't land "
        "near it.\n\n"
        "Today, on your way past, it bubbled. Twice. It almost felt like it said your name."
    ),
    "options": [
        {
            "label": "Drink from it",
            "description": "What's the worst that could happen?",
            "critical_success": "It tastes of lemonade and electricity. Within the hour, something about your body has changed in a way that is, honestly, quite exciting.",
            "success": "You take a sip. It fizzes all the way down. By teatime, you have noticed something new about yourself. Something extra.",
            "mild_success": "You drink a little. You feel funny for a day, then something small but definitely new happens to you.",
            "mild_failure": "You take a sip and immediately regret it. Your tongue glows for a week, but nothing else happens.",
            "failure": "It tastes of batteries and sadness. You spend two days being sick in colours you didn't know existed.",
            "critical_failure": "You drink it all. You glow, you hum, you see through time, and then you collapse. The doctors are fascinated and a little scared.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -25},
            "sets": {"flags": ["mut_random"]},
            "deadly": "Drank from the glowing puddle behind the chemical works",
        },
        {
            "label": "Bathe your feet in it",
            "description": "A gentle dip. Just the toes.",
            "critical_success": "Your toes tingle, then your legs, then everything. You walk away feeling marvellous, and noticeably different.",
            "success": "The puddle is warm and fizzy. By morning, something about you has changed. You're not sure you mind.",
            "mild_success": "Your feet glow for a while, and something new starts happening to you, slowly.",
            "mild_failure": "Your feet go numb and green. They're fine by Thursday. Mostly fine.",
            "failure": "Your socks dissolve, then your shoes. You walk home barefoot and luminous.",
            "critical_failure": "Your feet stick to the bottom of the puddle. Firefighters in protective suits have to dig you out.",
            "checks": {"health": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -20, "money": "-S"},
            "sets": {"flags": ["mut_random"]},
        },
        {
            "label": "Report it to the council",
            "description": "Somebody should do something.",
            "critical_success": "The council finally fences it off and gives you a certificate for civic duty. A scientist offers you a reward for the sample you didn't take.",
            "success": "The council sends someone in a protective suit. You get a thank-you letter and a free bin.",
            "mild_success": "The council says they'll 'look into it'. They don't, but you feel responsible and grown-up.",
            "mild_failure": "The council puts you on hold for three hours. The hold music is the puddle's hum.",
            "failure": "The council says the puddle has a permit. It has a permit.",
            "critical_failure": "The council fines you for 'disturbing a protected puddle'. You didn't know puddles could be protected.",
            "money_gained": {"critical_success": "+S"},
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_failure": {"council": "-1"}},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Walk away very fast",
            "description": "Nope.",
            "critical_success": "You walk away so fast you set a personal best. You feel fit, sensible and entirely unmutated.",
            "success": "You hurry past. Behind you, the puddle sighs. It sounds disappointed.",
            "mild_success": "You get away, though for days you have the strange feeling the puddle is following you.",
            "mild_failure": "You trip over a traffic cone and land right next to the puddle. It doesn't do anything. It just watches.",
            "failure": "You run, slip and step in it. Just one foot. Just for a second. It was enough to ruin a good shoe.",
            "critical_failure": "You run straight into a lamp post. When you wake up, the puddle is closer. You're sure of it.",
            "checks": {"health": 1},
            "money_lost": {"failure": "-XS"},
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"mutations": {"min": 1}},
                    "success": "You've had quite enough changes, thank you. You hurry past. The puddle sighs like it remembers you.",
                    "failure": "You slip and put one foot in it. After the last lot, you know exactly what that fizz means.",
                }
            ],
        },
    ],
}
