# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   bus_depot_biscuits [public_transport/depot_biscuits.py]: take_biscuits_to_the_picket_line on a win (in 6 to 14 days)
# --- End of story links ---

# The Day No Bus Came

EVENT = {
    "id": "bus_bus_strike_day",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Day No Bus Came",
    "description": "All the buses are on strike over who gets the last custard cream at the depot. You need to be on the other side of town, and it is a long way for legs.",
    "options": [
        {
            "label": "Walk it",
            "description": "One foot, then the other.",
            "critical_success": "You discover you love walking. You arrive early, pink and unstoppable.",
            "success": "A brisk trek and a real sense of achievement.",
            "mild_success": "You get there, on one good foot.",
            "mild_failure": "You get there so late that there's no point having gone.",
            "failure": "Blisters on blisters. You sit on a wall and reconsider everything.",
            "critical_failure": "You walk the wrong way for two hours and ruin your shoes on the ring road.",
            "checks": {
                "fitness": 1,
                "health": 1,
            },
            "effects": {
                "fitness": "+M",
                "health": "+S",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-S",
            },
            "money_lost": {"critical_failure": -80},
        },
        {
            "label": "Drive, and give lifts",
            "description": "You're the number 9 now.",
            "critical_success": "Your passengers insist on chipping in handsomely, and one brings you a cake.",
            "success": "A full car, good chat and petrol money from everyone.",
            "mild_success": "They all get there. One of them leaves a kipper under the seat.",
            "mild_failure": "Each passenger wants a different end of town.",
            "failure": "You scrape the car reversing for the fifth one.",
            "critical_failure": "A passenger insists he knows a short cut. The car is now in a hedge, you are in the steering wheel and the repairs are yours.",
            "conditions": {
                "flags": ["item_car"],
                "experiences": ["driving"],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
            },
            "money_gained": {
                "success": "+S",
                "critical_success": "+M",
            },
            "money_lost": {"failure": "-S", "critical_failure": -180},
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Take biscuits to the picket line",
            "description": "End it at the source.",
            "critical_success": "Your custard creams end the dispute in minutes. Drivers toot at you for the rest of your life.",
            "success": "They share the biscuits and go back to work by lunchtime.",
            "mild_success": "They eat the biscuits and agree to think about it.",
            "mild_failure": "You brought the wrong kind of biscuit. Now there's a second dispute.",
            "failure": "You're drawn into the talks and are still there at midnight.",
            "critical_failure": "You eat one on the way. The count is odd and the strike is extended a month, in your name.",
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "social": "-S",
                "stress": 15,
            },
            "sets": {
                "rep": {
                    "council": "+1",
                },
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_depot_biscuits",
                                "option": "bring_a_bigger_tin",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The drivers recognise your tin. They share the biscuits and go back to work "
                    "by lunchtime.",
                    "failure": "They were expecting the bigger tin. You're drawn into the talks and are "
                    "still there at midnight.",
                }
            ],
        },
        {
            "label": "Borrow a bus and drive it yourself",
            "description": "The depot knows you can.",
            "critical_success": "You run the whole route, collect the whole town and are paid out of a grateful biscuit tin.",
            "success": "A flawless run. The passengers have a whip-round.",
            "mild_success": "You get there, having stopped for everyone who waved.",
            "mild_failure": "You cannot find the doors button. It's a long morning with a full bus.",
            "failure": "You take a bollard with you, and the depot sends a bill.",
            "critical_failure": "You drive straight into the line of strikers. Nobody is hurt, but people think badly of you.",
            "conditions": {
                "happened": [
                    {
                        "event": "bus_new_driver",
                        "option": "take_the_wheel_yourself",
                        "outcome": "win",
                    }
                ],
                "experiences": ["driving"],
            },
            "effects": {"happiness": "+L", "money": "+S"},
            "difficulty": "hard",
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Get the announcer to appeal to them",
            "description": "They owe you a favour.",
            "critical_success": "The appeal is so moving that drivers weep at the depot and send a "
            "bus to your door for you alone.",
            "success": "A heartfelt appeal over every speaker in town. The buses are out by lunch.",
            "mild_success": "Two drivers come back.",
            "mild_failure": "The announcer gets as far as 'custard cream' and chokes up.",
            "failure": "The announcer reads out the engineering works by mistake.",
            "critical_failure": "Your name is broadcast as the person who wants the strike settled. "
            "Both sides would like a word.",
            "conditions": {
                "happened": [
                    {
                        "event": "bus_announcer_favour",
                        "option": "coach_them_through_it",
                        "outcome": "win",
                    }
                ]
            },
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
    ],
}
