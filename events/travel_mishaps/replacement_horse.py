# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_travel_replacement_horse [travel_mishaps/after_travel_replacement_horse.py]: organise_a_horse_queue on a win (in 2 to 8 days)
#   after_travel_replacement_horse_badly [travel_mishaps/after_travel_replacement_horse_badly.py]: organise_a_horse_queue on a loss (in 2 to 8 days)
# --- End of story links ---

# The Rail Replacement Horse

EVENT = {
    "id": "travel_replacement_horse",
    "title": "The Rail Replacement Horse",
    "description": (
        "Your train has been cancelled. The announcement says 'a rail "
        "replacement service is now waiting outside'. Outside there's a "
        "single horse, saddled, with a laminated sign round its neck that "
        "says 'ALL STATIONS'.\n\n"
        "Forty commuters look at the horse. The horse looks at its watch."
    ),
    "stages": ["young_adult", "adult"],
    "options": [
        {
            "label": "Ride the horse",
            "description": "You'll be late otherwise.",
            "critical_success": "You gallop into the city like a hero, overtaking every car. You arrive early. Your boss talks about your entrance for weeks.",
            "success": "A surprisingly lovely ride through the countryside. You arrive only a little late and very relaxed.",
            "mild_success": "You get there, but the horse stops at every station and won't hurry.",
            "mild_failure": "The horse takes you to its favourite field and refuses to move until lunch.",
            "failure": "The horse throws you into a hedge outside the station. The commuters film it.",
            "critical_failure": "The horse bolts for the motorway with you clinging to its neck.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_success": "You gallop into the city like a hero, overtaking every car. You arrive early. Mayor {mayor} shakes your hand just for the entrance.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "time_night_bus_middle_ages",
                                "option": "enter_the_joust_for_a_horse_home",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Is it? It is: a horse that knows the way, like the one that got you home from the Middle Ages. You arrive very relaxed.",
                    "failure": "The horse remembers you from somewhere medieval, and throws you into a hedge outside the station.",
                },
            ],
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Thrown from a rail replacement horse on the outskirts of town",
        },
        {
            "label": "Complain to the station",
            "description": "This is not a bus. You know your rights.",
            "critical_success": "The station apologise, refund your ticket and give you a year's free travel. Also, a pony, on a keyring.",
            "success": "You get a refund and a voucher for a coffee. Fair enough.",
            "mild_success": "They give you a form to fill in. It's in triplicate, but it works.",
            "mild_failure": "The man at the desk says the horse is 'a valid bus under section nine'.",
            "failure": "The horse files a counter-complaint about you. It wins.",
            "critical_failure": "You're banned from the railway for 'upsetting the replacement service'. The horse gets a medal.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "stress": "-S"},
        },
        {
            "label": "Work from home",
            "conditions": {"flags": ["has_job"]},
            "description": "Go back to bed. Answer emails in pyjamas.",
            "critical_success": "You have your most productive day ever. Your boss suggests you work from home forever.",
            "success": "A calm day of work from the sofa. Nobody notices you're in your pyjamas.",
            "mild_success": "Fine, though you join a video call with a cereal bowl on your head by mistake.",
            "mild_failure": "Your internet goes down. You spend the day playing cards with a pigeon at the window.",
            "failure": "Your boss calls and asks why you didn't take the horse like everyone else.",
            "critical_failure": "Your boss turns up at your house. On the horse.",
            "performance_lost": {"critical_failure": "-M", "failure": "-S"},
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
        {
            "label": "Organise a horse queue",
            "description": "Forty commuters, one horse. Order is needed.",
            "critical_success": "You organise a brilliant shared horse rota. The commuters adore you. You're elected Chairperson of the Horse Committee.",
            "success": "A tidy queue and fair turns. Everyone gets to work eventually. You make friends.",
            "mild_success": "The queue works, mostly, though one man in a suit tries to push in.",
            "mild_failure": "The queue descends into a shouting match. The horse leaves.",
            "failure": "The commuters riot. You end up in the middle, holding a ticket machine.",
            "critical_failure": "The commuters elect the horse as queue leader instead of you. It's very good at it.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "success": "A tidy queue and fair turns. Everyone gets where they're going eventually. You make friends.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
    ],
}
