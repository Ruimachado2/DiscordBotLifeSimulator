# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_home_high_lightbulb [home_life/after_home_high_lightbulb.py]: borrow_a_ladder_from_a_neighbour on a loss (in 2 to 8 days)
#   after_home_high_lightbulb_well [home_life/after_home_high_lightbulb_well.py]: borrow_a_ladder_from_a_neighbour on a win (in 2 to 8 days)
# --- End of story links ---

# The High Lightbulb

EVENT = {
    "id": "home_high_lightbulb",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The High Lightbulb",
    "description": (
        "The hallway bulb has gone. It is in a ceiling fitting just out "
        "of reach, in a stairwell with a drop, and every ladder you own "
        "is a chair.\n\n"
        "You have been living by torch for four days. The torch is also dying."
    ),
    "options": [
        {
            "label": "Stack chairs and stretch",
            "description": "Engineering is mostly confidence.",
            "critical_success": "The tower holds, the bulb clicks in, the hall glows. You feel like a hero of the domestic arts.",
            "success": "You wobble, wince, and fit the bulb. The hall is bright again.",
            "mild_success": "You fit the bulb, but the chair tower leans for the next hour as a warning.",
            "mild_failure": "You drop the new bulb. It breaks in an elegant arc across the floor.",
            "failure": "The tower folds slowly and you land on the sofa cushions you had very wisely arranged.",
            "critical_failure": "The tower folds fast. You land badly and the old bulb lands on you.",
            "checks": {"fitness": 1},
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_smoke_alarm_chirp",
                                "option": "stack_chairs_to_reach_the_ceiling",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "failure": "The tower folds, exactly as you remember. You knew which way to fall this time.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_smoke_alarm_chirp",
                                "option": "stack_chairs_to_reach_the_ceiling",
                            }
                        ]
                    },
                    "success": "You've stacked chairs in worse conditions, at 3 a.m., for a chirp. The bulb is in first go.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "diy_ladder_wobble", "option": "top_step", "outcome": "loss"}
                        ]
                    },
                    "success": "After the business with the top step, you check every chair twice. The hall is bright again.",
                },
            ],
        },
        {
            "label": "Borrow a ladder from a neighbour",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_borrowed_ladder",
                            },
                        ],
                    },
                    "mild_success": "Brenda lends you a ladder with no name plate at all. The bulb goes in. Neither of you mentions Kevin.",
                    "success": "Brenda lends you a ladder with a tiny brass plaque reading 'Sandra'. You don't ask. The bulb is in before you've reached the top.",
                    "failure": "Brenda says her ladder is 'on holiday'. You hear nothing for three days.",
                    "critical_success": "Brenda sends round a ladder called Trevor, with a biscuit tin and a box of spare bulbs strapped to him.",
                },
            ],
            "description": "They have one. You know they do.",
            "critical_success": "The neighbour hands over the ladder, a spare bulb and a cheery wave. Community in action.",
            "success": "You get the ladder and fit the bulb. The ladder comes back the same day, with a biscuit tin.",
            "mild_success": "You get the ladder but have to listen to a long story about its history.",
            "mild_failure": "The ladder is lent with conditions, a lecture and a tight deadline.",
            "failure": "They say they will check the shed, and you hear nothing for three days.",
            "critical_failure": "The ladder is the wrong height. They offer to come round and do it themselves. For an hour.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Live with the dark",
            "description": "It is only a hallway.",
            "critical_success": "You discover you can navigate the hall by feel. You also discover a candle collection and feel quite cosy.",
            "success": "The dark is peaceful. You stub your toe only twice.",
            "mild_success": "You adjust, slowly, and learn the exact place of every shoe.",
            "mild_failure": "You stub your toe on the same shoe four times in one evening.",
            "failure": "You meet a coat on the stairs in the dark and scream for longer than you would like.",
            "critical_failure": "You step on something small, round and loud on the stairs, and fall the whole way down. Something goes crunch, and it isn't the something.",
            "critical_failure_effects": {"health": -30},
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -15, "stress": "+S"},
        },
        {
            "label": "Buy a bulb on a stick",
            "description": "There is a gadget for this. Surely.",
            "critical_success": "The bulb-on-a-stick works first time. You are insufferably proud for a week.",
            "success": "The gadget grips the bulb and twists it in. A neat piece of engineering.",
            "mild_success": "After a few tries, the gadget finally agrees to cooperate.",
            "mild_failure": "The gadget holds the bulb but not the socket. The two are never introduced.",
            "failure": "The gadget costs more than the bulb and breaks in the first minute.",
            "critical_failure": "The gadget shatters the bulb in its grip, and your glasses wear a bit of the evidence.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "critical_success_sets": {"flags": ["mood_smug"]},
        },
    ],
}
