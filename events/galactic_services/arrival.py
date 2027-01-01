# The first card at Galactic Services (the character has just been left
# behind there). Only drawn on the first day or so away.

EVENT = {
    "id": "services_arrival",
    "title": "Welcome to Galactic Services",
    "place": "galactic_services",
    "weight": 8,
    "conditions": {"days_away": {"max": 1}},
    "description": (
        "The doors hiss shut behind you. You're standing in a mall with no windows, a "
        "ceiling that's a long way up and a sign that says 'GALACTIC SERVICES: THE NEXT ONE "
        "IS 40,000 LIGHT YEARS'. A jingle plays in a key you've never heard. A small "
        "plastic mascot called Pump-Pump waves from every wall.\n\n"
        "Your lift is nowhere to be seen. Somewhere, a very long way off, a saucer is "
        "pulling out of a car park."
    ),
    "options": [
        {
            "label": "Study the map",
            "description": "There's always a map, with a red dot that says 'YOU ARE HERE'.",
            "critical_success": "The map has a legend, a key and a clear note: 'SHUTTLE HOME: LEVEL 3, FROM DAY THREE'. You've never read a map so well.",
            "success": "You find the food court, the toilets and a shuttle stop marked 'HOME (EVENTUALLY)'. You feel almost in control.",
            "mild_success": "You work out where the toilets are, and a good café. The rest is a bit blurry.",
            "mild_failure": "The red dot is in a different place every time you look. It seems to be moving about to annoy you.",
            "failure": "The map is in four dimensions. You spend an hour in a corridor that's only there on Thursdays.",
            "critical_failure": "The map is a trap for tourists. It leads you, politely, into a shop selling maps.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["saucer_pilot"]},
                    "success": "You read saucer maps. In a minute you've found the food court, the toilets and a shuttle stop marked 'HOME (EVENTUALLY)'.",
                    "failure": "Your saucer lessons only covered this side of the Moon. You spend an hour in a corridor that's only there on Thursdays.",
                },
                {
                    "conditions": {"experiences": ["travelled"]},
                    "success": "You've read worse maps in worse stations. You find the food court, the toilets and the shuttle stop.",
                    "failure": "A year of seeing the world did not cover four dimensions. You lose an hour in a part-time corridor.",
                },
            ],
        },
        {
            "label": "Ask at the information desk",
            "description": "It's staffed by something with a lot of eyes and a name badge that says 'KEVIN'.",
            "critical_success": "Kevin is delighted, because nobody ever asks. He gives you a map, a free coffee and the shuttle times, and says, 'You're one of the good ones.'",
            "success": "Kevin explains the shuttle, the food court and the rules, in order, with a leaflet.",
            "mild_success": "Kevin is helpful but extremely slow. You leave with a leaflet and a very small headache.",
            "mild_failure": "Kevin sends you to Desk 12. Desk 12 sends you to Desk 3. Desk 3 is Kevin.",
            "failure": "Kevin says it's his lunch. His lunch lasts three hours. It's not a quick lunch.",
            "critical_failure": "Kevin gives you a form, then another, then a form for the forms. You are now, officially, a registered customer.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"stress": 20},
            "text_variants": [
                {
                    "conditions": {"flags": ["escaped_galactic_services"]},
                    "success": "'Oh, you again,' says Kevin, pleased, and hands you the same leaflet, which he has saved. He skips the rules you broke least.",
                    "mild_success": "Kevin remembers you, and remembers that you never said goodbye.",
                    "failure": "Kevin says people who get out do not normally come back, and goes to lunch to think about it.",
                }
            ],
        },
        {
            "label": "Find a seat and have a good think",
            "description": "There's a chair, a plant and a vending machine that hums your favourite song.",
            "critical_success": "You sit by the plant and, after an hour, the plant starts to speak. It's very wise, and has a lot of loyalty points.",
            "success": "You have a long, calm sit and decide you'll be fine. The vending machine seems to agree.",
            "mild_success": "You sit for an hour. It's something, though you can't say what.",
            "mild_failure": "The seat is warm and was recently somebody else's. They come back, and they're a very large crab.",
            "failure": "You sit for hours and watch the departures board. The only word you can read is 'DELAYED'.",
            "critical_failure": "The chair, it turns out, is a ride. It takes you round the whole mall, twice, at speed.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Browse the shops",
            "description": "If you're going to be stuck, you may as well have a look.",
            "critical_success": "You find a shop that sells only things you've always wanted. You don't buy any. You just look, and you've never been happier.",
            "success": "You browse for hours. The shops are strange and lovely, and the assistants are very kind.",
            "mild_success": "You browse. You buy a very small snow globe, and they gift-wrap it in a nebula.",
            "mild_failure": "Every shop sells socks. Different sock, different shop. You come away tired.",
            "failure": "A shop assistant follows you the whole time, whispering 'can I help?' It's very hard to concentrate.",
            "critical_failure": "You touch a display, and all of it falls over. A very polite alarm goes off, and it doesn't stop.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"mild_success": "-XS"},
            "critical_failure_effects": {"stress": 35},
        },
        {
            "label": "Ask if anyone here knows Glorp",
            "description": "Your old exchange student's family did love a service station.",
            "conditions": {"happened": [{"event": "alien_exchange_student"}]},
            "critical_success": "Glorp's cousin is on the desk. You get a staff discount, a warm bunk and directions to the shuttle that only staff know.",
            "success": "Everyone knows Glorp. Someone buys you a drink on the strength of it and shows you where things are.",
            "mild_success": "Somebody knew a Glorp. A different one. They're nice about it.",
            "mild_failure": "Glorp owes money here. You're asked about it.",
            "failure": "It means something rude in the local dialect.",
            "critical_failure": "Glorp's parents are still in the coffee queue. They ask you to hold their place. All day.",
            "effects": {"social": "+M", "stress": "-M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
