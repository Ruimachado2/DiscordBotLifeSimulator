# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   twilight_car_forty_one [twilight/car_forty_one.py]: answer_the_taxi_call on a win (in 3 to 8 days)
# --- End of story links ---

# The Hearing Aid Picks Up a Signal

EVENT = {
    "id": "twilight_hearing_aid_signals",
    "stages": ["senior"],
    "weight": 1,
    "title": "The Hearing Aid Picks Up a Signal",
    "description": (
        'Your new hearing aid is a marvel. You can hear the birds, the kettle and, since this morning, a taxi firm in Doncaster.\n\n"Car forty-one, you are needed at the Co-op," says a deep, rough voice from somewhere behind your left ear. You are quite sure you didn\'t order one.'
    ),
    "options": [
        {
            "label": "Listen in for fun",
            "description": "Better than the radio.",
            "critical_success": "You become the best-informed pensioner in the county. By teatime you know every cabbie's cat's name and have never been happier.",
            "success": "You hear a tender argument about a lift to the dentist. It is gripping.",
            "mild_success": "It is mostly directions, but you enjoy a lovely story about a roundabout.",
            "mild_failure": "Half an hour of silence and then a man saying 'right' for a long time.",
            "failure": "A burst of static makes you drop your tea.",
            "critical_failure": "It is very loud and then it is the national anthem, for some reason, for ten minutes.",
            "text_variants": [
                {
                    "conditions": {"flags": ["abducted"]},
                    "success": "Between taxi calls you catch a familiar beeping from a long way up. Someone is saying you were a lovely guest.",
                    "critical_success": "The taxi firm fades and a saucer comes through, asking after you by name. They play you a request.",
                    "failure": "A burst of beeping you remember from the examination table makes you drop your tea.",
                    "mild_failure": "It's mostly taxis, with one bleep asking if you still have the leaflet.",
                },
            ],
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Take it back to the ear expert",
            "key": "take_it_back_to_the_audiologist",
            "description": "It's still under guarantee.",
            "critical_success": "The ear expert fixes it in seconds and gives you a free box of batteries and a kind word.",
            "success": "It is tuned back to local frequencies. You can hear your own kettle again.",
            "mild_success": "They fix the signal, but the aid now plays a faint hum when it rains.",
            "mild_failure": "You wait two hours and are told to come back next week.",
            "failure": "The ear expert can't hear the taxi and decides you are making a fuss.",
            "critical_failure": "They swap the batteries and you hear nothing but the receptionist's phone calls for a week.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Answer the taxi call",
            "description": "Someone has to.",
            "critical_success": "You send car forty-one to the Co-op with such authority that the firm sends a cheque and a thank-you card.",
            "success": "Car forty-one gets to the Co-op on time and the grateful dispatcher sends you a fruit basket.",
            "mild_success": "A taxi arrives, though not the right one. Everyone is polite about it.",
            "mild_failure": "You say 'over' at the wrong moment and are told to be quiet.",
            "failure": "A very confused man in Doncaster shouts at you and you shout back.",
            "critical_failure": "You accidentally send three taxis to your own front door. They all want paying.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"money": "-XS"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Turn it off for a quiet afternoon",
            "description": "Peace at last.",
            "critical_success": "The silence is golden. You nap beautifully and wake up with the answer to a crossword you gave up on.",
            "success": "The quiet is blissful, and you spend the afternoon with a jigsaw and a pot of tea.",
            "mild_success": "It is quiet, though you miss a delivery man knocking and a bit of gossip.",
            "mild_failure": "You can't hear the doorbell and a visitor leaves a note and a cross face.",
            "failure": "You turn it up by mistake and the entire street hears your tea being poured.",
            "critical_failure": "You can't find the on-off button for three days and spend them shouting at the kettle.",
            "checks": {"health": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
