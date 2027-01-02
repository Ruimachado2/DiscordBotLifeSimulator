# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_neighbour_parcel_hostage [neighbours/after_neighbour_parcel_hostage.py]: write_a_ransom_note_back on a win (in 2 to 8 days)
#   after_neighbour_parcel_hostage_badly [neighbours/after_neighbour_parcel_hostage_badly.py]: write_a_ransom_note_back on a loss (in 2 to 8 days)
# --- End of story links ---

# The Parcel Hostage

EVENT = {
    "id": "neighbour_parcel_hostage",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Parcel Hostage",
    "description": (
        "A delivery card says your parcel was left with the neighbour at "
        "number 9. Number 9 has slipped a note under your door. It's made "
        "of letters cut out of a newspaper.\n\n"
        "'WE HAVE YOUR PARCEL. LEAVE ONE PACKET OF CUSTARD CREAMS BY THE "
        "BINS AT MIDNIGHT. COME ALONE.'"
    ),
    "options": [
        {
            "label": "Pay the ransom",
            "description": "Custard creams by the bins. Midnight.",
            "critical_success": "Your parcel comes back gift-wrapped, with a thank-you card and a second parcel that isn't yours. It's a nice lamp.",
            "success": "At midnight, the biscuits vanish and your parcel appears. A smooth swap.",
            "mild_success": "Your parcel comes back, opened. They've borrowed the socks inside, just once.",
            "mild_failure": "They take the biscuits and return a parcel. It's a brick with 'MORE' written on it.",
            "failure": "A fox eats the biscuits before number 9 arrives. Number 9 thinks you tricked them.",
            "critical_failure": "You wait by the bins at midnight and get collected by the recycling lorry. It takes hours to get out.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"money": "-XS", "happiness": "+M", "stress": "-M"},
        },
        {
            "label": "Go and get it back",
            "key": "mount_a_rescue",
            "description": "Over the fence, in black clothing.",
            "critical_success": "You sneak in like a burglar and get back your parcel and every parcel number 9 has ever stolen. The street holds a party.",
            "success": "You sneak in, grab your parcel and leave a single custard cream to show you were there. Amazing.",
            "mild_success": "You get the parcel, but leave a shoe in their hedge. Number 9 has it on a mantelpiece now.",
            "mild_failure": "The fence is taller than it looked. You get stuck on top, in the dark, until the milkman helps.",
            "failure": "Number 9 has a burglar alarm, a dog and a sprinkler. All three get you.",
            "critical_failure": "You fall off the fence on to number 9's prize-winning cactus collection.",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": -25},
            "deadly": "Fell on a neighbour's prize cactus collection rescuing a parcel",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_welly_in_oak",
                                "option": "climb_up_after_it",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After the oak at the fête, a back window is easy. You rescue your parcel and leave a single custard cream.",
                }
            ],
        },
        {
            "label": "Call the delivery company",
            "description": "Surely they can sort this out.",
            "critical_success": "The delivery company sends a hostage expert in a bright yellow vest. The parcel is returned and you get a voucher.",
            "success": "After an hour on hold you get through. They send a van and quietly sort it out.",
            "mild_success": "They agree to 'look into it'. Your parcel turns up a week later on the wrong doorstep, but it turns up.",
            "mild_failure": "You're on hold for six hours. The hold music is now stuck in your head for ever.",
            "failure": "The delivery company leaves another card saying a parcel was left with number 9. It's a different parcel.",
            "critical_failure": "The company sends all your future parcels to number 9 'as requested'. You did not request it.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Write a ransom note back",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "war_hostage",
                                "option": "mount_a_daring_rescue",
                                "outcome": "win",
                            }
                        ]
                    },
                    "mild_success": "You mention you've done hostage rescues. The parcel is back, a bit squashed.",
                    "success": "Number 9 remembers who got the hostage out of that shed. The parcel is back in ten minutes with an apology.",
                },
            ],
            "description": "Answer with letters cut from a newspaper.",
            "critical_success": "Your note is a masterpiece. Number 9 is so impressed that they return the parcel with a fruitcake and an apology.",
            "success": "'RETURN THE PARCEL OR I TELL EVERYONE ABOUT YOUR GNOMES.' The parcel is back in an hour.",
            "mild_success": "Number 9 replies and you're now pen pals. You get the parcel back eventually, after twelve letters.",
            "mild_failure": "Cutting out all those letters takes two days. By then they've opened the parcel.",
            "failure": "You glue your fingers together and have to ask number 9 for help.",
            "critical_failure": "You cut up the newspaper with your lottery ticket in it, and it was a winner.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Say the Chief wants it",
            "description": "No biscuits will change hands.",
            "critical_success": "It comes back with a packet of custard creams for your trouble. They'd no idea it was yours.",
            "success": "It comes back with an apology made of newspaper letters.",
            "mild_success": "It's on your step within the hour.",
            "mild_failure": "You get the box back, and they keep the bubble wrap.",
            "failure": "A second note arrives. It now wants two packets, 'Chief'.",
            "critical_failure": "Number 9 doesn't recognise your authority, and has opened the parcel to prove it.",
            "key": "member_demand_release",
            "conditions": {
                "flags": [
                    "member_neighbours",
                ],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
