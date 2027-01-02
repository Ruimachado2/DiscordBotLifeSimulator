# The Ten-Second Recipe

EVENT = {
    "id": "net_ten_second_recipe",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Ten-Second Recipe",
    "description": (
        "You filmed a ten-second video of yourself making 'a quick tea' by pouring cold "
        "beans over a crumpet and sighing. It is now the most-watched recipe in the country.\n\n"
        "A famous chef has called it 'an insult'. A different chef has called it 'bold'. "
        "A food magazine wants to know the exact measurements. There were none."
    ),
    "options": [
        {
            "label": "Do a full tutorial",
            "description": "Measurements, tips and a very serious voice.",
            "critical_success": "Your tutorial is so earnest it goes round the world. A cookbook deal follows, featuring 'Beans Over Crumpet, Seriously'.",
            "success": "Viewers love your serious voice and cook along. You get a flood of delighted messages.",
            "mild_success": "The tutorial is fine, mostly watched by people who want to laugh at it. They still hit follow.",
            "mild_failure": "You praise the crumpet too much. A food scientist writes a long reply about the crumpet.",
            "failure": "Your serious voice makes the dish worse. People call it 'sad toast'.",
            "critical_failure": "You burn the crumpet on camera. The smoke alarm goes off and your neighbours are in the shot.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Reply to the famous chef",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_florian_apron"]},
                    "success": "You reply wearing Florian Scorch's own apron. The other chef takes one look and backs down. Your numbers soar.",
                    "failure": "Florian Scorch himself asks, publicly, what you're doing in his apron making that. You are left with a lot of mocking comments.",
                }
            ],
            "description": "With another, even worse recipe.",
            "critical_success": "The chef tries your reply recipe on air and, against all odds, says it is 'actually rather good'. You are now friends.",
            "success": "Your reply is cheeky and the internet loves it. Posts about you against the chef keep lots of people watching.",
            "mild_success": "The chef doesn't reply, but a lot of people do. It's a draw.",
            "mild_failure": "The chef replies with a very polite, very devastating review. You read it twice.",
            "failure": "The chef posts a masterclass in how to ruin you. You are left with a lot of mocking comments.",
            "critical_failure": "The chef tags a food critic, and then an entire guild of cooks. You hide under a duvet.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Quietly make a better lunch",
            "description": "A real one, with a plate and everything.",
            "critical_success": "Your actual lunch is so good you finally relax. A neighbour smells it and brings pudding.",
            "success": "A proper meal and a peaceful hour. The internet feels very far away.",
            "mild_success": "A decent sandwich is made, and nobody complains. A modest triumph.",
            "mild_failure": "You realise you are out of bread and the beans are all gone too.",
            "failure": "You make an excellent lunch but drop it on the floor. Fans would be appalled, and you are quiet about it.",
            "critical_failure": "You burn the lunch and the crumpet video is still trending. You eat cereal in the dark.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "health": "+XS"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Sell it as a 'meal kit'",
            "description": "One tin of beans and one crumpet. Premium.",
            "critical_success": "The kit sells out, there is a waiting list and a supermarket asks to sell a version. You are now rich from beans.",
            "success": "Crumpet kits sell well. You have a stack of orders and a very sticky kitchen.",
            "mild_success": "You sell a dozen kits. People are more amused than hungry.",
            "mild_failure": "The kits arrive late, crushed and slightly warm. Reviews mention the smell.",
            "failure": "A customer complains the crumpet was 'not a crumpet'. You are inspected.",
            "critical_failure": "A kit is mistaken for a hazard. The postal service sends you a very formal letter.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "stress": "+XS"},
            "failure_effects": {"money": "-S"},
        },
    ],
}
