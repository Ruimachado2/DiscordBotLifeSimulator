# Bath Day

EVENT = {
    "id": "pet_bath_day",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Bath Day",
    "description": "{pet} has rolled in something. You do not want to know what. It has a smell with layers, and it is slowly making its way into the carpet.\n\n{pet} has worked out what the bath is for and is sitting at the top of the stairs, refusing to move.",
    "conditions": {"pets": {"min": 1}},
    "options": [
        {
            "label": "Run the bath and coax gently",
            "description": "Patience and treats.",
            "critical_success": "{pet} climbs into the bath like a tiny lord and sits there happily. You both come out smelling of lavender and feeling proud.",
            "success": "A bit of sweet talk and a sausage does the trick. {pet} is clean and a little offended.",
            "mild_success": "{pet} gets wet, mostly, and so do you. The smell has dropped to a sensible level.",
            "mild_failure": "{pet} escapes halfway through and shakes in the hall. The hall is now clean too, in a way.",
            "failure": "The bath water gets cold while you wait. {pet} falls asleep in the laundry basket.",
            "critical_failure": "{pet} leaps from the bath and runs a lap of the house, leaving a trail of suds. The ceiling has suds on it.",
            "checks": {"social": 1},
            "effects": {"stress": "+S", "happiness": "+S", "health": "+XS"},
        },
        {
            "label": "Make it a game",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "pet_smelly_roll"}]},
                    "success": "{pet} has done this before. So have you: bubbles first, questions later. A rare victory.",
                    "failure": "You slip chasing a bubble. {pet}, who knows all about rolling in things, watches.",
                }
            ],
            "description": "Splashing counts as fun.",
            "critical_success": "It becomes a game of bubble chase and {pet} is the champion. You laugh so hard that you forget the smell.",
            "success": "You blow bubbles and {pet} chases them straight into the bath. A rare victory.",
            "mild_success": "The game works for a minute or two. Then it stops working, but the job is mostly done.",
            "mild_failure": "{pet} wins the game by leaving the bathroom. You were meant to lose.",
            "failure": "You slip on the wet floor trying to chase a bubble. {pet} watches.",
            "critical_failure": "A bubble goes in your eye and you stumble into the towel rail. {pet} finishes the game alone.",
            "checks": {"happiness": 1, "fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+XS"},
        },
        {
            "label": "Book a professional groomer",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "pet_smelly_roll", "option": "take_pet_to_the_groomer"}
                        ]
                    },
                    "success": "The same groomer opens the door, sees {pet}, sighs and does a beautiful job anyway.",
                    "failure": "The groomer remembers you. {pet} gets a very silly haircut, which may be revenge.",
                }
            ],
            "description": "Let someone else deal with the smell.",
            "critical_success": "The groomer sends {pet} back in a bow, perfectly clean, with a certificate. The groomer also says you are a good owner.",
            "success": "{pet} comes back smelling lovely and looking a bit smug. Worth every penny.",
            "mild_success": "The groomer does a good job, though they ask what the smell was. You say you do not know.",
            "mild_failure": "The groomer charges extra for handling something 'dangerous'.",
            "failure": "The groomer gives {pet} a very silly haircut. {pet} is clean, and also ridiculous.",
            "critical_failure": "The groomer refuses the job at the door, and you go home with a very smelly pet and a very small refund.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "stress": "-M", "happiness": "+S"},
            "money_gained": {"critical_failure": "+XS"},
        },
        {
            "label": "Open all the windows and wait",
            "description": "It will wear off. Eventually.",
            "critical_success": "A gust of wind and a rainstorm do the job for you. The smell is gone, and the carpet looks brighter.",
            "success": "After a day the smell has almost gone and you find you are used to it.",
            "mild_success": "The smell is still there but is now mostly outside.",
            "mild_failure": "The windows let in a wasp, and the smell stays.",
            "failure": "Visitors arrive and say, very kindly, that the house smells 'lived in'.",
            "critical_failure": "The smell makes a neighbour knock to ask if you are all right. It is a very long conversation.",
            "checks": {"health": 1},
            "effects": {"stress": "+S", "health": "-XS"},
        },
    ],
}
