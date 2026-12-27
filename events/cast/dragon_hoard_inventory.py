# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_dragon_assessor [cast/dragon_assessor.py]: count_it_all_with_him on a win (in 5 to 15 days), if its conditions hold
# --- End of story links ---

# Mr Smouldersby needs a hand counting his own shiny things.

EVENT = {
    "id": "cast_dragon_hoard_inventory",
    "title": "The Inspector's Hoard",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 2,
    "conditions": {"cast": {"dragon": "met"}},
    "description": "{dragon} arrives looking sheepish, for a dragon. The tax office has asked him to declare his own hoard, and he has lost count at eleven thousand spoons.\n\n'It must be exact,' he says. 'I, of all people.'",
    "options": [
        {
            "label": "Count it all with him",
            "description": "Bring a flask.",
            "critical_success": "You finish with every spoon accounted for. He weeps with joy and presses a heavy gold coin into your hand.",
            "success": "The figures balance. He shakes your whole arm and pays you for your time.",
            "mild_success": "You get most of it counted, and he pays you something for the effort.",
            "mild_failure": "You lose your place at the goblets and have to go home.",
            "failure": "You sneeze during the coins and he has to start again from one.",
            "critical_failure": "You walk out with a teaspoon stuck to your jumper. He thinks the worst.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+S"},
            "sets": {"cast": {"dragon": "+2"}},
            "failure_sets": {"cast": {"dragon": "-2"}},
        },
        {
            "label": "Polish the best pieces",
            "description": "A job that wants elbows.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_dragon_courtesy_call",
                                "outcome": "win",
                                "option": "invite_him_in_for_tea",
                            },
                        ],
                    },
                    "success": "He serves you tea from his second-best goblet, as you once served him, and admires your polishing over the rim.",
                    "failure": "You scratch his favourite goblet. 'I only ever scorched your tea things slightly,' he says.",
                },
            ],
            "critical_success": "The hoard gleams so brightly that he has to wear his reading glasses. He calls you an artist.",
            "success": "He admires himself in a tray for some minutes and thanks you sincerely.",
            "mild_success": "Some of it shines. He is fairly pleased.",
            "mild_failure": "You polish one thing for an hour and it turns out to be a tin lid.",
            "failure": "You scratch his favourite goblet. He holds it and says nothing.",
            "critical_failure": "The polish catches light when he leans in. It is a long evening.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "sets": {"cast": {"dragon": "+1"}},
            "failure_sets": {"cast": {"dragon": "-1"}},
        },
        {
            "label": "Suggest he rounds it up",
            "description": "Who's going to check?",
            "critical_success": "He is shocked, then thinks about it, then laughs until the gutters rattle. It is the first joke he has understood.",
            "success": "He will not do it, but he is grateful that somebody offered.",
            "mild_success": "He pretends not to have heard, with a small smile.",
            "mild_failure": "He gives you a short talk on honesty. It isn't short.",
            "failure": "He writes your name down under 'Persons Who Round Up'.",
            "critical_failure": "He calls it conspiracy to fib to the Revenue and fines you there and then.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "sets": {"cast": {"dragon": "+1"}},
            "failure_sets": {"cast": {"dragon": "-2"}},
        },
        {
            "label": "Say you're busy",
            "description": "Spoons are not your department.",
            "critical_success": "He understands completely. Later a silver spoon arrives, with a note saying it would only have spoiled the total.",
            "success": "He sighs a warm sigh and takes it well.",
            "mild_success": "He goes off muttering numbers. No harm done.",
            "mild_failure": "He sits on the step and counts aloud, within earshot.",
            "failure": "He takes it to heart and remembers it.",
            "critical_failure": "He asks what you are busy with, and whether you've declared it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"cast": {"dragon": "-1"}},
        },
    ],
}
