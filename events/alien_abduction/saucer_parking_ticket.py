# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_alien_saucer_parking_ticket [alien_abduction/after_alien_saucer_parking_ticket.py]: add_a_second_ticket on a win (in 2 to 8 days)
#   after_alien_saucer_parking_ticket_badly [alien_abduction/after_alien_saucer_parking_ticket_badly.py]: add_a_second_ticket on a loss (in 2 to 8 days)
# --- End of story links ---

# A saucer parked across the drive gets a parking ticket

EVENT = {
    "id": "alien_saucer_parking_ticket",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Double Yellow Lines, Triple Yellow Moons",
    "description": (
        "A saucer is hovering across the end of your drive, right over the dropped "
        "kerb, so nothing with wheels is getting in or out. It's very quiet and very shiny. "
        "Somebody has already tucked a parking ticket under one of its landing legs.\n\n"
        "You're running late, and the ticket is in your handwriting. You didn't write it."
    ),
    "options": [
        {
            "label": "Knock on the hull and ask politely",
            "description": "People respond to good manners.",
            "critical_success": "A hatch opens and an embarrassed alien, tray of tea in hand, apologises, moves the saucer and gives you a free fortnight of tailwinds on your commute.",
            "success": "A small hatch opens, an apology floats out, and the saucer lifts away with a cheerful wobble. You get to work on time.",
            "mild_success": "Someone inside says 'two minutes', and it's eleven. But it does go, and you only get a little cross.",
            "mild_failure": "The hatch opens, someone looks at you, closes it again, and the saucer stays exactly where it is for a bit longer.",
            "failure": "A voice says 'blue badge' very firmly. You haven't got one and you aren't sure what theirs looks like.",
            "critical_failure": "The saucer hums back at you in a rude register. A traffic warden turns up and gives you a ticket, too.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_success": "A hatch opens and an embarrassed alien, tray of tea in hand, apologises, moves the saucer and gives you a free fortnight of tailwinds.",
                    "success": "A small hatch opens, an apology floats out, and the saucer lifts away with a cheerful wobble. You're only a bit late.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Take the bus",
            "description": "Not worth the argument.",
            "critical_success": "The bus is empty, warm and on time, and you sit at the front and read the whole way. It's the nicest commute in months.",
            "success": "The bus comes right away and you actually enjoy the ride. By the time you're back, the saucer has gone.",
            "mild_success": "The bus is a bit packed but it gets you there. You're only a few minutes late.",
            "mild_failure": "The bus is delayed, and the driver blames 'something shiny on Maple Road'. You are very late indeed.",
            "failure": "You're stuck behind the same saucer's other saucer on the bus route. It is a long morning.",
            "critical_failure": "The bus is cancelled and you stand at the stop for an hour. A saucer hovers overhead, almost looking sorry.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_success": "The bus is empty, warm and on time, and you sit at the front and read the whole way. It's the nicest bus ride in months.",
                }
            ],
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"stress": "+XS", "fitness": "+XS"},
        },
        {
            "label": "Add a second ticket",
            "description": "Fight bureaucracy with bureaucracy.",
            "critical_success": "Your ticket is so official that the saucer pays it on the spot, in coins that turn out to be real. You get a refund of your own, plus a bit extra.",
            "success": "The saucer pays up and leaves, and your stern note stays pinned to your gate for a week. You feel powerful.",
            "mild_success": "The saucer shuffles off with your ticket stuck to its side. A fair compromise, and you're only slightly late.",
            "mild_failure": "Your ticket is the wrong form. A small arm reaches out, takes it, and returns it marked 'try again'.",
            "failure": "The saucer issues you a counter-ticket for 'obstructing a landing zone'. It is more official than yours.",
            "critical_failure": "A swarm of tiny forms descends on you from the saucer. You spend the whole day filling them in, with a pen that runs out.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "You sign it 'Councillor'. The saucer pays up at once and apologises to the whole ward.",
                    "failure": "The saucer issues a counter-ticket, and copies in the rest of the council.",
                },
            ],
        },
        {
            "label": "Wait it out with a cuppa",
            "description": "It'll move eventually.",
            "critical_success": "While you wait, an alien comes out and shares a flask of something warm and unnameable. It's the best tea you've ever had, and you've both agreed on all the football.",
            "success": "You finish a brew and half a biscuit. The saucer drifts off quietly, as if embarrassed.",
            "mild_success": "It takes the whole morning, but you read half a book and eat two biscuits. It's quite calming, really.",
            "mild_failure": "The saucer doesn't move for hours, so you take a sick day. The tea goes cold and you get bored.",
            "failure": "The saucer finally leaves at dusk. You've missed the whole day, and your boss doesn't buy 'a UFO'.",
            "critical_failure": "The saucer stays overnight. In the morning it has a parking ticket again, and so do you.",
            "performance_lost": {"failure": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "failure": "The saucer finally leaves at dusk. You've missed the whole day, and nobody you stood up buys 'a UFO'.",
                    "mild_failure": "The saucer doesn't move for hours, so you cancel your plans. The tea goes cold and you get bored.",
                }
            ],
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Move the saucer yourself",
            "description": "You've had lessons. Round the back of the Moon.",
            "conditions": {"experiences": ["saucer_pilot"]},
            "critical_success": "You reverse it into a space the size of a bath, first go. The owner comes out applauding and pays you to teach their cousin.",
            "success": "Mirror, signal, hover. You move it round the corner and are early for once.",
            "mild_success": "You move it, but now it's across someone else's drive.",
            "mild_failure": "The handbrake is in a place you don't have.",
            "failure": "You take out the gate post on lift-off.",
            "critical_failure": "You hit reverse, overshoot and leave a fresh dent in the Moon.",
            "effects": {"happiness": "+M", "money": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Flash your loyalty card",
            "description": "Valued customers have rights.",
            "critical_success": "The saucer is mortified. It moves at once and puts a month's parking money through your door.",
            "success": "'So sorry, valued customer.' It moves, and you get to your day.",
            "mild_success": "It moves over just enough to squeeze past.",
            "mild_failure": "It offers you an abduction by way of apology and waits for an answer.",
            "failure": "The card has expired.",
            "critical_failure": "It clamps your gate post until you renew.",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "conditions": {"flags": ["item_alien_loyalty_card"]},
        },
    ],
}
