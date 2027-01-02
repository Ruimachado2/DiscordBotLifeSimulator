# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   swim_brendas_noodle [swimming_baths/brendas_noodle.py]: keep_up_with_brenda on a big win (in 4 to 14 days)
# --- End of story links ---

# Aqua Aerobics with Brenda

EVENT = {
    "id": "swim_aqua_aerobics",
    "stages": ["adult", "senior"],
    "title": "Aqua Aerobics with Brenda",
    "description": "You've wandered into Brenda's aqua aerobics class. Brenda is seventy, carries a foam noodle like a royal sceptre and lets nobody leave.",
    "options": [
        {
            "label": "Keep up with Brenda",
            "description": "Kick for your life.",
            "critical_success": "You beat Brenda at her own noodle moves. She cries, hands you the sceptre and retires for the afternoon.",
            "success": "You keep pace and are invited to the coffee afterwards, which is the real honour.",
            "mild_success": "You keep up for two songs, then float.",
            "mild_failure": "Your knees complain loudly.",
            "failure": "You're splashed, overtaken and corrected by everyone's gran at once.",
            "critical_failure": "You keep up with Brenda through the Jolly Frog, the Angry Frog and the forbidden Frog. Something goes pop. You float off, smiling, and Brenda crosses you off her list.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "fitness": "+M",
                "health": "+S",
            },
            "failure_effects": {
                "health": -20,
            },
            "critical_success_sets": {
                "flags": ["mood_pumped"],
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "swim_brendas_noodle",
                                "option": "turn_it_into_a_gentle_float",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Brenda heard about your floating and works you twice as hard. You keep pace and earn the coffee.",
                    "failure": "'This isn't a lie down,' says Brenda, who heard. You're splashed, overtaken and corrected by everyone's gran.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fitness_new_year_dip",
                                "option": "swim_out_to_the_buoy_with_them",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "'You're the one who swam to the buoy with the Bobbles,' says Brenda, and you are invited to the coffee, which is the real honour.",
                    "failure": "The sea was easier. You're splashed, overtaken and corrected by everyone's gran at once.",
                },
            ],
            "deadly": "Did the Jolly Frog a little too hard",
        },
        {
            "label": "Gossip at the back",
            "description": "The real class happens here.",
            "critical_success": "You learn everything about everyone and are never, ever suspected.",
            "success": "Excellent gossip, gentle bobbing, a very good morning.",
            "mild_success": "Good gossip, though you have to do star jumps as a penalty.",
            "mild_failure": "Brenda hears you and makes you demonstrate.",
            "failure": "The story you tell is about the woman beside you.",
            "critical_failure": "Sound carries over water. The whole town knows what you said by teatime.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "social": "-M",
            },
            "failure_sets": {
                "rep": {
                    "neighbours": "-1",
                },
            },
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Do your own moves",
            "description": "Make up a noodle dance.",
            "critical_success": "The class abandons Brenda and copies you. It's the most beautiful thing the pool has seen.",
            "success": "Your moves catch on. Brenda pretends they were hers.",
            "mild_success": "Two people copy you. Brenda notices and gives you a hard look.",
            "mild_failure": "You whack a stranger with your noodle and have to apologise for a while.",
            "failure": "You're demoted to a smaller noodle.",
            "critical_failure": "You're escorted from the water by Brenda personally.",
            "conditions": {
                "personality": {
                    "daring": {
                        "min": 1,
                    },
                },
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
    ],
}
