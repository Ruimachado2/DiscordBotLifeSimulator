# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_ail_sleepless_week [ailments/after_ail_sleepless_week.py]: sleep_in_the_shed on a loss (in 2 to 8 days)
#   after_ail_sleepless_week_well [ailments/after_ail_sleepless_week_well.py]: sleep_in_the_shed on a win (in 2 to 8 days)
# --- End of story links ---

# A car alarm with stamina

EVENT = {
    "id": "ail_sleepless_week",
    "title": "The Alarm",
    "weight": 3,
    "description": "A car alarm down the road has been going off every nine minutes for six nights. You can hear it when it isn't going. You think you may be able to see it.",
    "options": [
        {
            "label": "Go and complain to the owner",
            "key": "go_and_have_it_out_with_the_owner",
            "description": "In your dressing gown.",
            "critical_success": "They're very sorry, fix it at once and bring you a lasagne.",
            "success": "A firm word and the night is silent.",
            "mild_success": "They promise to look at it. It only goes off twice more.",
            "mild_failure": "Nobody answers. You stand in the drizzle knocking.",
            "failure": "A shouting match wakes the whole street, and you shake for days.",
            "critical_failure": "The owner sets the alarm off on purpose, all week. You fall to pieces.",
            "checks": {"social": 1},
            "effects": {"stress": "-L", "social": "+S"},
            "failure_effects": {"stress": "+XL", "health": "-S"},
        },
        {
            "label": "Stuff your ears and endure",
            "description": "Mind over matter.",
            "critical_success": "You reach a state of total calm that monks would envy.",
            "success": "The earplugs hold and you sleep.",
            "mild_success": "You doze between blasts.",
            "mild_failure": "An earplug goes missing somewhere worrying.",
            "failure": "No sleep at all. You pour tea into your shoe.",
            "critical_failure": "After a tenth night awake you walk into a door and then weep at a spoon.",
            "checks": {"stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": 30, "health": -25},
        },
        {
            "label": "Sleep in the shed",
            "description": "It's further away.",
            "critical_success": "The shed is silent and cosy. You may never go back indoors.",
            "success": "You sleep very deeply among the flowerpots.",
            "mild_success": "You sleep, with a rake for company.",
            "mild_failure": "The alarm carries perfectly to the shed.",
            "failure": "It's freezing and you wake with a bad, rattling chest.",
            "critical_failure": "The shelf of paint tins comes down on you at four in the morning.",
            "checks": {"health": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"health": -25, "stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_magician_spare_dove",
                                "option": "let_him_stay",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The dove comes too and coos just loud enough to cover the car alarm. You sleep very deeply among the flowerpots.",
                    "failure": "The dove comes too, and it turns out to have views on sheds. Between it and the alarm, you're up all night.",
                }
            ],
        },
        {
            "label": "Sleep in the surgery waiting room",
            "description": "That chair never let you down.",
            "critical_success": "You sleep all day and all night in your old chair and wake feeling brand new.",
            "success": "The radiator, the slow clock, the chair. Bliss.",
            "mild_success": "You get an hour before someone's cough starts up.",
            "mild_failure": "Your chair is taken.",
            "failure": "They recognise you and make you sit on the stool.",
            "critical_failure": "You wake after closing with a car alarm going off outside this window too.",
            "conditions": {
                "happened": [
                    {"event": "wait_long_wait_nap", "option": "have_a_proper_nap", "outcome": "win"}
                ]
            },
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Read the letter you saved",
            "description": "For a bad day, you said. This is the sixth bad night.",
            "conditions": {
                "happened": [
                    {
                        "event": "cast_postie_your_reply",
                        "option": "put_it_away_for_a_bad_day",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "Halfway down you've written 'try the back bedroom'. You do, and sleep for eleven hours.",
            "success": "It's so calm and sensible that you drop off before the signature.",
            "mild_success": "It helps, and you doze between alarms.",
            "mild_failure": "You lie awake admiring how well you write.",
            "failure": "The letter is mainly about how well you're sleeping.",
            "critical_failure": "You start writing back, and by dawn you've done nine pages and no sleeping.",
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
