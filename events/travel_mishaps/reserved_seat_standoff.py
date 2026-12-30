# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_travel_reserved_seat_standoff [travel_mishaps/after_travel_reserved_seat_standoff.py]: politely_ask_him_to_move on a win (in 2 to 8 days)
#   after_travel_reserved_seat_standoff_badly [travel_mishaps/after_travel_reserved_seat_standoff_badly.py]: politely_ask_him_to_move on a loss (in 2 to 8 days)
# --- End of story links ---

# The Reserved Seat

EVENT = {
    "id": "travel_reserved_seat_standoff",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Someone Is in Your Seat",
    "description": (
        "Seat 42A is yours. It says so on the little screen above it, and on your ticket, and in your heart. A man with a briefcase is sitting in it with his shoes off.\n\n"
        "The train is packed, and he has not looked up once."
    ),
    "options": [
        {
            "label": "Politely ask him to move",
            "description": "A cough, then a smile.",
            "critical_success": "He leaps up, apologises, and gives you his own packet of shortbread. You sit down to the best journey of your life.",
            "success": "He grumbles a little and moves. The seat is still warm, but it is yours.",
            "mild_success": "He moves, but takes his time, and sighs in a way you will think about until Crewe.",
            "mild_failure": "He says he was here first, which is not how seat numbers work. You stand and think about this.",
            "failure": "He puts his headphones on. A large one. You are visibly ignored.",
            "critical_failure": "He turns out to be seat 42A's other ticket holder. A dispute of four stations follows, with a guard and a diagram.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+XS"},
        },
        {
            "label": "Take another seat",
            "description": "Pick your battles.",
            "critical_success": "You find a table seat by the window with nobody next to you and a view of a field of very sociable horses.",
            "success": "You find a quiet spare seat and settle down. The man in 42A never knows he has won.",
            "mild_success": "The only seat left is facing backwards, but it's got a plug socket.",
            "mild_failure": "The seat you take is by the toilet door. You get to know everyone's shoes.",
            "failure": "The new seat is reserved too, and you move four times before Doncaster.",
            "critical_failure": "You sit on a coat that turns out to contain a sandwich. The sandwich's owner is behind you.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "travel_quiet_carriage"}]},
                    "success": "You find a spare seat, well away from the Quiet Carriage and its man with opinions about sandwiches.",
                    "failure": "The only free seat is opposite the man from the Quiet Carriage. He looks at your bag for a sandwich.",
                }
            ],
        },
        {
            "label": "Fetch the guard",
            "description": "That is what the lanyard is for.",
            "critical_success": "The guard arrives with a clipboard and the voice of a headteacher. The man moves, apologises to the whole carriage and buys you a coffee.",
            "success": "The guard asks to see his ticket. It is for the next day. He is shown to the door at the next station.",
            "mild_success": "The guard sorts it out, but it takes three station stops and a form.",
            "mild_failure": "The guard says it is not really his area, and wanders off.",
            "failure": "The guard sides with the man, because he has a briefcase.",
            "critical_failure": "The guard asks to see your ticket and finds you are on the wrong train entirely. You are not in the wrong seat; you are in the wrong county.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"money": "-XS"},
        },
        {
            "label": "Sit on his briefcase",
            "description": "A bold choice of upholstery.",
            "critical_success": "He cannot object, because the briefcase is full of other people's lost property. He moves out of sheer embarrassment and you keep a nice scarf.",
            "success": "He yelps, stands up and you swap places, briefcase and all, with great dignity.",
            "mild_success": "He mutters and shuffles up. You sit on half a briefcase, which is nothing to be proud of.",
            "mild_failure": "You sit on something that squeaks. It is not a briefcase.",
            "failure": "The briefcase pops open and a sandwich explodes into the aisle. People film it.",
            "critical_failure": "The briefcase contains a trombone, which makes a sound that you will hear again in dreams.",
            "checks": {"health": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "-S"},
        },
    ],
}
