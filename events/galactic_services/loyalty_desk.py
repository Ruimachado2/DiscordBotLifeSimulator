# Galactic Services: the rewards desk. A character with the abduction loyalty
# card (item_alien_loyalty_card) gets an extra option.

EVENT = {
    "id": "services_loyalty_desk",
    "title": "The Rewards Desk",
    "place": "galactic_services",
    "weight": 2,
    "description": (
        "A bright pink desk says 'PUMP-PUMP REWARDS: EVERY LITRE COUNTS'. Behind it, a "
        "smiling attendant is stamping a card, very slowly, for a customer who has been "
        "there for a very long time. The customer has a long beard and a tiny trolley.\n\n"
        "'Are you a member?' the attendant asks. 'Members get twice the points and half "
        "the sympathy.'"
    ),
    "options": [
        {
            "label": "Show your abduction loyalty card",
            "description": "It's the one the aliens gave you. It has a lot of stamps.",
            "conditions": {"flags": ["item_alien_loyalty_card"]},
            "difficulty": "easy",
            "critical_success": "The attendant gasps. You're a Platinum Abductee, with a lifetime pass, a lanyard and a free coffee, forever. People in the queue bow.",
            "success": "The attendant scans your card and beams. 'Nine abductions! The tenth is free!' You get a free coffee and an upgrade to the best seat in the house.",
            "mild_success": "The attendant scans your card, frowns, and says it's 'mostly valid'. You get a biscuit.",
            "mild_failure": "The card is from a different franchise. The attendant is sorry, in a very official voice.",
            "failure": "The card is out of date, in a different galaxy. The attendant files a report on you.",
            "critical_failure": "The card sets off an alarm. It's been reported stolen. By you, apparently, in a previous life.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Join the rewards scheme",
            "description": "It's free. It's always free. It's never really free.",
            "critical_success": "You get the card, the lanyard and a free surprise, which is a day off from worrying. The attendant says you're really good at this.",
            "success": "You sign up, and get a stamp, a free coffee and a sticker. Everyone is thrilled.",
            "mild_success": "You sign up. The card has a lot of terms, in a very small font. It's a start.",
            "mild_failure": "You sign up, and the form asks for your blood type. You give it, because it's easier.",
            "failure": "You sign up, and are immediately subscribed to forty newsletters, none of which is in a language you know.",
            "critical_failure": "You sign up, and the form says you've just agreed to 'a year of service'. You didn't know what that meant. You do now.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S", "money": "-XS"},
        },
        {
            "label": "Chat to the man with the trolley",
            "description": "He's been here since before the mall had a roof.",
            "critical_success": "He tells you about the secret way out, the old way, a back door in the car park. He gives you a map, and a very small biscuit. You feel properly looked after.",
            "success": "He tells you about the place, its history and its people. You enjoy a very long, very good chat.",
            "mild_success": "He tells you a story that's mostly about a biscuit. It's a good biscuit story.",
            "mild_failure": "He talks for an hour, and you're not sure what he said. You smile and nod a lot.",
            "failure": "He's a very grumpy man, and tells you at length about the rewards scheme. It's a long, hard lesson.",
            "critical_failure": "He's a very grumpy man, and he tells you every complaint he has, in order, with dates. You're there until dark.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["travelled"]},
                    "success": "You've been round the world and he's been round this mall for sixty years. You swap stories for an hour and both feel better.",
                    "failure": "He's heard of every place you've been and didn't like any of them. It's a long, hard hour.",
                }
            ],
        },
        {
            "label": "Walk away. Rewards are a trap.",
            "description": "Never trust a pink desk.",
            "critical_success": "You walk away so confidently that the attendant is impressed, and so is the man with the trolley. For one moment, you're the only person in the building who's free.",
            "success": "You walk away, feeling a bit pleased with yourself. The desk lets you go.",
            "mild_success": "You walk away. Somebody gives you a leaflet. It's quite good.",
            "mild_failure": "You walk away, and are followed by a cheerful drone with a clipboard.",
            "failure": "You walk into a glass door. It's the one thing in the building that's very well made.",
            "critical_failure": "You walk away, and into a rewards stand. It topples, loudly, and the whole mall turns to look.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}
