# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   bus_machine_replaced [public_transport/machine_replaced.py]: ask_how_it_is on a win (in 8 to 20 days)
# --- End of story links ---

# The Ticket Machine Is Upset

EVENT = {
    "id": "bus_ticket_machine_sulk",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Ticket Machine Is Upset",
    "description": "A ticket machine at the station displays: NOBODY EVER ASKS HOW I AM. There is a queue behind you, and your train is in four minutes.",
    "options": [
        {
            "label": "Ask how it is",
            "description": "Briefly.",
            "critical_success": "It pours out its heart in under a minute, then prints you a lifetime of goodwill and a free return.",
            "success": "It feels much better, and knocks something off your fare by way of thanks.",
            "mild_success": "It says 'fine' in a cross voice, but sells you a ticket.",
            "mild_failure": "It takes your money and the whole four minutes.",
            "failure": "It tells you about the man with the sticky coins. The train leaves.",
            "critical_failure": "It decides you're its only friend and will not give your card back.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "success": "+XS",
                "critical_success": "+S",
            },
            "money_lost": {
                "mild_failure": "-XS",
                "critical_failure": "-S",
            },
            "sets": {
                "rep": {
                    "appliances": "+1",
                },
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_machine_replaced",
                                "option": "start_a_petition",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "'STILL HERE, THANKS TO YOU,' says the screen, and knocks something off your "
                    "fare.",
                    "failure": "It reads you every name on your petition. The train leaves.",
                }
            ],
        },
        {
            "label": "Give it a firm thump",
            "description": "Tried and tested.",
            "critical_success": "Every coin it has ever swallowed comes pouring out. The queue divides it fairly.",
            "success": "It gasps and spits out your ticket.",
            "mild_success": "It gives you a ticket to somewhere not quite right.",
            "mild_failure": "You hurt your hand. It prints HA.",
            "failure": "It sounds an alarm. A man in a bright work vest gives you a fine.",
            "critical_failure": "The screen cracks, and the appliances of the district hear of it by teatime.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "health": -15,
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-M",
            },
            "failure_sets": {
                "rep": {
                    "appliances": "-1",
                },
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "freak_vending_machine_grudge", "option": "rock_the_machine"}
                        ]
                    },
                    "mild_failure": "It has been talking to a vending machine. You hurt your hand. It prints HA.",
                    "failure": "'I've heard about you and the crisps,' flashes the screen, and it sounds an alarm. A man in a bright work vest gives you a fine.",
                },
            ],
        },
        {
            "label": "Jump on without one",
            "description": "Worry later.",
            "critical_success": "No inspector, a clean seat and a stranger's unopened packet of shortbread.",
            "success": "You get away with it, and being a criminal feels quite exciting.",
            "mild_success": "You get away with it, but sweat through every stop.",
            "mild_failure": "You're caught at the barrier and buy the ticket after all.",
            "failure": "Penalty fare. The machine watches from the platform.",
            "critical_failure": "You're marched off between two officials past everybody you've ever met.",
            "checks": {
                "stress": -1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": 20,
            },
            "money_lost": {
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-M",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_goose_inspector",
                                "option": "hide_in_the_toilet",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "failure": "The inspector is a goose, and geese remember faces. Penalty fare.",
                    "success": "You spot a peaked cap with a beak under it, change carriages in time and feel excitingly like a criminal.",
                },
            ],
        },
    ],
}
