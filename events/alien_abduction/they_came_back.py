# They Came Back
# Final part of the alien abduction story.

EVENT = {
    "id": "alien_return",
    "conditions": {"flags": ["alien_implant"]},
    "weight": 2,
    "once": True,
    "title": "They Came Back",
    "description": (
        "3 a.m. Your room fills with white light and the hum is back, "
        "louder than ever. A tall grey figure stands at the end of "
        "your bed and holds out a long, thin hand.\n\n"
        'In your head, a calm voice says: "Come with us."'
    ),
    "options": [
        {
            "label": "Go with them",
            "description": "When will you get another chance like this?",
            "critical_success": "You see the rings of Saturn up close and come home with a souvenir mug that no lab on Earth can identify.",
            "success": "You see the Earth from orbit and come home a week later, changed forever.",
            "mild_success": "The trip is amazing, but they bring you back a month late and the fridge has become its own ecosystem.",
            "mild_failure": "They show you the Moon, then drop you off at the wrong end of the motorway in your pyjamas.",
            "failure": "They drop you off in the wrong country. With no passport.",
            "critical_failure": "They drop you off in the middle of the ocean, on a very confused fishing boat. It takes six weeks and every penny of your emergency money to get home.",
            "critical_failure_effects": {"stress": 30},
            "money_lost": {"critical_failure": -100},
            "checks": {"happiness": 1, "health": 1},
            "effects": {"happiness": "+XL", "intelligence": "+L", "social": "-M"},
            "sets": {"personality": {"curious": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "alien_dating_match",
                                "option": "go_for_dinner",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've dated one of their lot, so you know to take your own lunch. You come home a week later, changed.",
                    "failure": "You mention your date from Andromeda. It was the wrong thing to say. They drop you in the wrong country.",
                },
            ],
        },
        {
            "label": "Fight them off",
            "description": "Grab the nearest lamp.",
            "critical_success": "One perfect swing and the visitor flees through the wall. A small apology card arrives the next morning.",
            "success": "You land a lucky hit and the visitor flees. They won't be back.",
            "mild_success": "You chase the visitor off, but you've broken the lamp, the bedside table and a toe.",
            "mild_failure": "The lamp bounces off the visitor and straight into your forehead. You wake up on the floor with a lump the size of an egg.",
            "failure": "The lamp passes straight through it. You wake up with a headache.",
            "critical_failure": "The visitor catches the lamp and hands it back, harder. You wake up in hospital three days later, bandaged from head to foot.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "money_lost": {"mild_success": "-S"},
            "effects": {"happiness": "+M", "stress": "-S", "health": "-S"},
            "failure_effects": {"health": "-XXL"},
            "deadly": "Challenged a spaceship to a fistfight",
        },
        {
            "label": "Ask them to fix the world",
            "description": "Climate, war, the price of rent...",
            "critical_success": "They agree to fix everything. Rents fall, buses run on time, and every lost sock in the world finds its pair.",
            "success": "They agree to help with one problem. Your local bus now runs on time.",
            "mild_success": "They fix one problem: the pothole outside your house. It's a very nice repair. You'll take it.",
            "mild_failure": "They make a note, nod politely and leave a leaflet. It's in a language nobody can read.",
            "failure": "They listen, then shake their heads. Humanity is on its own.",
            "critical_failure": "They misunderstand and fix the weather to permanent drizzle. Somehow everyone knows it was your idea.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M", "happiness": "+L"},
        },
        {
            "label": "Hide under the duvet",
            "description": "If you can't see them, they can't see you.",
            "critical_success": "The light fades and the hum stops for good. In the morning, your duvet has been mysteriously washed and ironed.",
            "success": "After a long silence, the light fades. You think it's finally over.",
            "mild_success": "The light fades eventually, but you spend the rest of the night too hot to move and too scared to come out.",
            "mild_failure": "They leave, but one of them sits on the end of your bed for an hour first, just breathing.",
            "failure": "You feel a gentle tap on the duvet. They're very patient.",
            "critical_failure": "They tuck you in, then take your duvet with them. You can see it some nights, flying over the house like a flag.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "-XS"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Ask after your old loyalty card",
            "description": "Surely the tenth one is free.",
            "conditions": {"flags": ["item_alien_loyalty_card"]},
            "critical_success": "They check. You've earned a free ride anywhere and back. You choose the seaside, on a Saturday in perfect weather, and they wait in the car park.",
            "success": "The calm voice says, 'Ah. A valued customer,' and offers you a complimentary trip another night. You go back to sleep with a free mug.",
            "mild_success": "They stamp it and leave. That's one more towards the next one.",
            "mild_failure": "The card has expired. They take you anyway, to renew it.",
            "failure": "The card is for the other fleet. There is a tense silence.",
            "critical_failure": "It's a deeply offensive thing to show this particular species. Your ceiling is missing till spring.",
            "effects": {"happiness": "+L", "stress": "-S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
