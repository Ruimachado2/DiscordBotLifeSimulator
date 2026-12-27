# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   bus_announcer_favour [public_transport/announcer_favour.py]: thank_the_nearest_speaker on a win (in 5 to 12 days)
# --- End of story links ---

# The Announcer Has a Soft Spot

EVENT = {
    "id": "bus_announcer_knows_you",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Announcer Has a Soft Spot",
    "description": "The platform speakers crackle. 'The delayed 8:15 is delayed,' says the announcer, 'and may I say, {name}, that's a lovely coat.'\n\nYou are alone on platform two. You can't see any cameras.",
    "options": [
        {
            "label": "Thank the nearest speaker",
            "description": "Manners cost nothing.",
            "critical_success": "The announcer is so pleased that every train you catch for a month arrives early, with your name in lights.",
            "success": "'You're welcome, love,' says the speaker, and your train pulls in at once.",
            "mild_success": "The announcer says it was nothing, then goes on about it for ten minutes.",
            "mild_failure": "You're thanking the speaker when a school trip arrives.",
            "failure": "It was talking to a different {name}. It says so, at volume.",
            "critical_failure": "The announcer takes it as encouragement and describes the rest of your outfit, less kindly, to three platforms.",
            "checks": {
                "social": 1,
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
            "critical_success_sets": {
                "flags": ["mood_smug"],
            },
        },
        {
            "label": "Ask when the train is due",
            "description": "While you have its ear.",
            "critical_success": "It gives you the real time, something no passenger has ever been given. You tell everyone, and are briefly worshipped.",
            "success": "It drops its voice and tells you to try platform one. It's right.",
            "mild_success": "It says 'soon', but in a special way.",
            "mild_failure": "It says it doesn't like to be used.",
            "failure": "It goes quiet and sulks. All trains are cancelled until it feels better.",
            "critical_failure": "It gives you the time of a train that left in 1987, and you wait for it.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_announcer_favour",
                                "option": "coach_them_through_it",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'For my coach? Anything.' It drops its voice and tells you to try platform "
                    "one. It's right.",
                    "failure": "It wants to practise the engineering works on you first. All trains wait "
                    "until it has finished.",
                }
            ],
        },
        {
            "label": "Take the coat off and leave",
            "description": "Nobody likes to be watched.",
            "critical_success": "You walk, find the coat was far too warm anyway and arrive glowing with health.",
            "success": "The walk does you good. Behind you, faintly, 'Was it something I said?'",
            "mild_success": "You get there on foot, chilly but private.",
            "mild_failure": "You get there on foot, frozen.",
            "failure": "You leave the coat on a bench and it's gone when you go back.",
            "critical_failure": "The announcer broadcasts that you've abandoned a coat. Police, sniffer dog, the lot, and the coat is never returned.",
            "difficulty": "easy",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
            },
            "failure_effects": {
                "health": "-S",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
    ],
}
