# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_ail_toothache [ailments/after_ail_toothache.py]: tie_it_to_a_door on a loss (in 2 to 8 days)
#   after_ail_toothache_well [ailments/after_ail_toothache_well.py]: tie_it_to_a_door on a win (in 2 to 8 days)
# --- End of story links ---

# The tooth that won't be ignored

EVENT = {
    "id": "ail_toothache",
    "title": "The Tooth",
    "weight": 3,
    "description": "A back tooth has started to throb in time with your heartbeat. The waiting list for the dentist is very long.",
    "options": [
        {
            "label": "Ignore it bravely",
            "description": "Chew on the other side.",
            "critical_success": "It stops by itself and never troubles you again.",
            "success": "After a grumpy afternoon it settles down.",
            "mild_success": "It dulls to a mutter you can live with.",
            "mild_failure": "You can't sleep and you snap at a lamp post.",
            "failure": "Your face swells like rising bread dough and you can't eat for days.",
            "critical_failure_effects": {"health": -35, "stress": 25},
            "critical_failure": "It turns into a raging infection. You're very ill indeed before anyone sorts it.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -30, "stress": 25},
        },
        {
            "label": "Queue at the emergency clinic",
            "description": "Bring a book. A long one.",
            "critical_success": "You're seen at once by a dentist with warm hands and a gentle voice.",
            "success": "Five hours later it's fixed.",
            "mild_success": "They patch it and tell you to come back, one day.",
            "mild_failure": "The clinic closes just as your number comes up.",
            "failure": "You catch something dreadful from the waiting room.",
            "critical_failure": "They take out the wrong tooth, then the right one, and you bleed all the way home.",
            "checks": {"social": 1},
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"health": "-L", "stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_pension_queue",
                                "option": "bring_a_flask_and_join",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You wait like an expert, hot drink and all. Five hours later it's fixed.",
                },
            ],
        },
        {
            "label": "Tie it to a door",
            "description": "A traditional method.",
            "critical_success": "Out it comes, nice and clean. You keep it in a jar with pride.",
            "success": "One slam and it's gone.",
            "mild_success": "It comes out on the third slam.",
            "mild_failure": "The door handle comes off instead.",
            "failure": "Half the tooth comes out. The other half is furious.",
            "critical_failure": "The door opens towards you at full speed.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -25, "happiness": "-S"},
        },
        {
            "label": "Ask the fish in the tank to help",
            "key": "ask_the_tank_fish_to_put_in_a_word",
            "description": "The fish are your friends.",
            "critical_success": "The fish splashes the appointment book open at today. You're seen at once, painlessly.",
            "success": "The fish makes a fuss, the dentist looks up and you're squeezed in.",
            "mild_success": "The fish gets you an appointment, though it's at an odd hour.",
            "mild_failure": "The fish is asleep and the tooth is not.",
            "failure": "The receptionist does not take bookings from fish.",
            "critical_failure": "You're found arguing with the tank, clutching your jaw, and sent to another surgery.",
            "conditions": {
                "happened": [
                    {"event": "wait_dentist_fish", "option": "confess_to_it", "outcome": "win"}
                ]
            },
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Hold Mr Frost's mug to it",
            "description": "It's been in the freezer since he brought it back.",
            "conditions": {
                "happened": [
                    {
                        "event": "cast_vendor_mug",
                        "option": "taste_what_s_in_it",
                        "outcome": "success",
                    }
                ]
            },
            "critical_success": "The ache freezes, gives up and never comes back. You feel marvellous about everything.",
            "success": "A lovely deep cold. The tooth goes quiet.",
            "mild_success": "It numbs it nicely for the afternoon.",
            "mild_failure": "Your whole face goes numb except the tooth.",
            "failure": "The mug sticks to your cheek and you answer the door wearing it.",
            "critical_failure": "It's so cold the tooth cracks, and the dentist charges extra for frost.",
            "difficulty": "easy",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"health": "-XS"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
