# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   diy_key_returns [diy/key_returns.py]: drop_it_down_a_drain on high failure (in 1 to 4 days)
# --- End of story links ---

# The Key That Opens Too Much

EVENT = {
    "id": "diy_key_cutting",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Key That Opens Too Much",
    "description": "You had a spare key cut at the hardware shop. On the way home you notice that it fits your front door, a phone box and a passing van.",
    "options": [
        {
            "label": "Take it back",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_key_returns",
                                "option": "hand_it_in_at_the_hardware_shop",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The key cutter remembers the last one. He cuts you a plain one very slowly, and doesn't test it on anything.",
                    "failure": "'Not you again,' he says, and says you must have done something to it.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_hardware_aisle",
                                "option": "ask_the_man_in_the_apron",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The man in the brown apron recognises you and swaps it for an ordinary, boring, excellent key.",
                },
            ],
            "description": "That's not right.",
            "critical_success": "The key cutter is so grateful for your honesty that he gives you his entire tip jar.",
            "success": "He swaps it for an ordinary, boring, excellent key.",
            "mild_success": "He files a bit off. Now it only opens sheds.",
            "mild_failure": "He insists he only cuts keys and doesn't do miracles.",
            "failure": "He says you must have done something to it.",
            "critical_failure": "In front of the whole shop, he says you've been messing with the key.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Try it on everything",
            "description": "Only looking.",
            "critical_success": "You open a forgotten cupboard at the town hall, return what's in it and get a handsome reward.",
            "success": "You let a locked-out stranger back in and they're thrilled.",
            "mild_success": "You open one shed. There's nothing but a smell.",
            "mild_failure": "You get stuck in a phone box.",
            "failure": "Someone sees you trying their gate and tells you off.",
            "critical_failure": "You open the council's pigeon loft. Forty pigeons move in with you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+XS", "stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "standing": {"critical_success": {"council": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}, "flags": ["mood_paranoid"]},
        },
        {
            "label": "Drop it down a drain",
            "description": "No good can come of it.",
            "critical_success": "The drain makes a satisfied noise and spits back a gold coin.",
            "success": "Plop. Problem solved.",
            "mild_success": "It's gone, but so is your real key, which was on the same ring until a second ago. You fish that back.",
            "mild_failure": "You drop the wrong key.",
            "failure": "The key is waiting on your doormat.",
            "critical_failure": "Both keys go. The locksmith is delighted.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
    ],
}
