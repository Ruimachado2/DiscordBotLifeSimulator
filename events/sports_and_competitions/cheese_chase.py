# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_sport_cheese_chase [sports_and_competitions/after_sport_cheese_chase.py]: roll_down_like_a_log on a loss (in 2 to 8 days)
#   after_sport_cheese_chase_well [sports_and_competitions/after_sport_cheese_chase_well.py]: roll_down_like_a_log on a win (in 2 to 8 days)
# --- End of story links ---

# The Great Cheese Chase

EVENT = {
    "id": "sport_cheese_chase",
    "title": "The Great Cheese Chase",
    "description": (
        "Every year the village of Lower Wobbling rolls a 20-kilo wheel "
        "of cheese down the steepest hill in the county, and everyone "
        "throws themselves after it. This year you have somehow signed up.\n\n"
        "The hill is wet. The cheese is enormous. The ambulance is "
        "already parked at the bottom, engine running."
    ),
    "options": [
        {
            "label": "Sprint after the cheese",
            "description": "Pure speed. No plan. Glory awaits.",
            "critical_success": "You catch the cheese halfway down and keep running. The village crowns you Cheese Champion for life and names a cheddar after you.",
            "success": "You fly down the hill like a majestic gazelle, catch the cheese and are carried through the village on a sea of shoulders. You eat cheese for a year.",
            "mild_success": "You catch the cheese at the bottom, but only after a spectacular somersault. You win, with grass stains in places you didn't know you had.",
            "mild_failure": "You slide down most of the hill on your back and finish fifth with a sprained wrist and a mouthful of grass. The crowd still cheers.",
            "failure": "You tumble the entire way down, overtake the cheese, and are then run over by the cheese. The local paper's headline is just 'CHEESED'.",
            "critical_failure": "You bounce off the hill, the cheese and a marquee before landing on the ambulance. You wake up in hospital in a full-body cast with a cheese-shaped bruise.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "stress": "+XS"},
            "failure_effects": {"health": "-XXL", "happiness": -15},
            "deadly": "Flattened by a runaway wheel of cheese",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "school_cheese_trip", "option": "lean_over_for_a_better_look"}
                        ]
                    },
                    "success": "Clive from the school trip is at the top, shouting about curds. You fly down like a gazelle, catch the cheese and are carried through the village.",
                    "mild_success": "You catch it second. Clive tells you afterwards, at length, what a lovely cheese you missed.",
                    "failure": "You remember, too late, that a wheel like this weighs about as much as a Year 11. You are run over by the cheese.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "school_cheese_trip", "option": "ask_clive_lots_of_questions"}
                        ]
                    },
                    "success": "Clive from the school trip is at the top, shouting about curds. You fly down like a gazelle, catch the cheese and are carried through the village.",
                    "mild_success": "You catch it second. Clive tells you afterwards, at length, what a lovely cheese you missed.",
                    "failure": "You remember, too late, that a wheel like this weighs about as much as a Year 11. You are run over by the cheese.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "school_cheese_trip", "option": "raid_the_free_samples"}
                        ]
                    },
                    "success": "Clive from the school trip is at the top, shouting about curds. You fly down like a gazelle, catch the cheese and are carried through the village.",
                    "mild_success": "You catch it second. Clive tells you afterwards, at length, what a lovely cheese you missed.",
                    "failure": "You remember, too late, that a wheel like this weighs about as much as a Year 11. You are run over by the cheese.",
                },
            ],
        },
        {
            "label": "Roll down like a log",
            "description": "Become the cheese. Think like the cheese.",
            "critical_success": "You roll so perfectly you overtake the cheese, the crowd and a low-flying pigeon. The judges invent a new category just to give you a trophy.",
            "success": "Your smooth roll is perfect. You reach the bottom before the cheese has even started. The judges are confused but give you a medal.",
            "mild_success": "You roll straight down and finish third. You can't stand up for twenty minutes, but you get a bronze medal and a lot of applause.",
            "mild_failure": "You roll straight, then sideways, then into the commentary box. The microphone picks up every word you say. Local radio apologises.",
            "failure": "You roll off course, through a hedge, through a garden party and into a duck pond. The ducks award you nothing.",
            "critical_failure": "You roll off the side of the hill, through a farmyard and into the back of a lorry heading north. A confused driver brings you back two days later.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+L", "stress": "-M"},
        },
        {
            "label": "Bring a snowboard",
            "description": "Technically not against the rules.",
            "critical_success": "You land a spinning trick, catch the cheese one-handed and glide into the car park. A sponsor signs you on the spot.",
            "success": "You surf down the hill in style, grab the cheese mid-air and land a perfect trick. The village changes the rules the next morning.",
            "mild_success": "You get halfway down in style, then fall, but the cheese bounces off your head into your arms. It counts. Just.",
            "mild_failure": "The snowboard sticks in the wet grass and you slide the rest of the way on your bottom. You finish, technically, without the board.",
            "failure": "The snowboard has no idea what to do on grass. You stop instantly while your body continues without you, cheese-first, into a tent of morris dancers.",
            "critical_failure": "The board finds grip at exactly the wrong moment and launches you over the crowd, a hedge and into the vicar's garden party. Into the trifle.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "sets": {"personality": {"daring": "+1"}},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Run the cheese betting stall",
            "description": "Let others risk their necks. You hold the money.",
            "critical_success": "The council asks you to run the betting every year. You go home with a very full cash box and a free wheel of cheese.",
            "success": "Your cheese betting stall makes more money than any before it, and you buy everyone in the ambulance a cup of tea.",
            "mild_success": "An outsider wins and you have to pay out a lot. You go home with a small profit and some cheese.",
            "mild_failure": "A gust of wind scatters half your betting slips. To be fair, you pay out on everything and barely break even.",
            "failure": "A rogue cheese crashes through your stall at 70mph. Your money is scattered across three fields and partly eaten by a cow.",
            "critical_failure": "The cheese rolls into your cash box and the crowd chasing it rolls over you. You lose the money, the stall and both shoes.",
            "checks": {"money": 1, "intelligence": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "-S"},
            "standing": {"critical_success": {"council": "+1"}},
        },
    ],
}
