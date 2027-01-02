# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_hammock_flip [freak_accidents/after_freak_hammock_flip.py]: turn_it_into_a_stretch on a loss (in 2 to 8 days)
#   after_freak_hammock_flip_well [freak_accidents/after_freak_hammock_flip_well.py]: turn_it_into_a_stretch on a win (in 2 to 8 days)
# --- End of story links ---

# A relaxing hammock afternoon goes wrong in slow motion.

EVENT = {
    "id": "freak_hammock_flip",
    "title": "The Hammock Situation",
    "description": (
        "You have, at last, put up the hammock. It has two trees, one cushion and a "
        "small table for a cold drink. It is the only calm afternoon of your year.\n\n"
        "You climb in. The hammock does a very slow, very elegant roll. You are now "
        "hanging upside down with a sandwich."
    ),
    "options": [
        {
            "label": "Stay calm and wriggle out",
            "description": "You don't need to look good doing it.",
            "critical_success": "You somersault out on to the lawn and land perfectly on your feet. The neighbour, watching, claps, and the sandwich is untouched.",
            "success": "A long, careful wriggle and you are out. The hammock is righted and the sandwich is eaten, as planned.",
            "mild_success": "You come out in a heap, but everything is still on the table. Mostly.",
            "mild_failure": "You wriggle for ten minutes and end up on your back on the grass, a bit tired and quite cross.",
            "failure": "The hammock gives a final twist and drops you on the table. The drink is on your lap and the sandwich is in the hedge.",
            "critical_failure": "You fall out head first into the rhubarb. The rhubarb wins easily.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"stress": "-S", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Call for help",
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "{partner} comes out, looks at you upside down with a sandwich and helps, after taking your order for later.",
                    "failure": "{partner} takes a photo first and says it's going on the fridge.",
                }
            ],
            "description": "Somebody must be home.",
            "critical_success": "Your neighbour arrives with a ladder, a flask and a lot of gentle advice. You make friends over tea, still upside down.",
            "success": "Someone hears and helps you out. They are very kind and say it happens all the time. It does not.",
            "mild_success": "A passing jogger helps, with a lot of giggles. You pretend you meant to be there.",
            "mild_failure": "Nobody comes. The wind starts to pick up. You eat the sandwich upside down, to pass the time.",
            "failure": "A delivery driver hears you, takes a photo and leaves a delivery card.",
            "critical_failure": "You shout so loudly that you upset a wasp. The wasp and the hammock are now your whole afternoon.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "+XS"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Turn it into a stretch",
            "text_variants": [
                {
                    "conditions": {"flags": ["gym_regular"]},
                    "success": "All that training pays off. You do a set of upside-down sit-ups and feel better than you have in weeks.",
                    "failure": "You try the move you do at the gym. There are no mats here. The hammock folds you like a taco.",
                }
            ],
            "description": "This is basically yoga.",
            "critical_success": "You hang there, breathe deeply and feel a deep release. Every worry slips off and you rise, refreshed, to a golden evening.",
            "success": "You hang, you stretch and, after a while, you feel better than you have in weeks.",
            "mild_success": "Your back clicks twice, a lot of blood goes to your head and it feels like progress.",
            "mild_failure": "You discover a muscle you had never met. It does not enjoy the introduction.",
            "failure": "You stretch the wrong way and the hammock folds shut like a taco. You stay stuck for a while, very embarrassed.",
            "critical_failure": "A branch gives a gentle crack and you come down with the whole hammock. The tree is very upset with you.",
            "critical_failure_effects": {"health": -30},
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Cut the rope with the bread knife",
            "description": "Quick and bold. Maybe too bold.",
            "critical_success": "The rope cuts cleanly, you drop onto a soft pile of cushions and the afternoon is saved. Very good aim.",
            "success": "A quick cut and you flop to the ground, uninjured. A new hammock is ordered the same day.",
            "mild_success": "The rope goes, and so does the sandwich. A small price to pay.",
            "mild_failure": "The knife is blunt and the rope is tough. It takes four minutes and a lot of swearing.",
            "failure": "You cut the wrong rope. The hammock swings, and you, your table and your drink all crash down.",
            "critical_failure": "You cut both ropes, drop through the hammock and land on the barbecue. It is cold, thankfully, and a bit rude.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
            "money_lost": {"success": "-S"},
        },
        {
            "label": "Web yourself the right way up",
            "description": "One thread to the branch.",
            "conditions": {"flags": ["spider_powers"]},
            "critical_success": "You turn yourself the right way up, spin a second hammock above the first and finish the sandwich upstairs.",
            "success": "A flick of the wrist and you swing gently upright. Not a crumb lost.",
            "mild_success": "You get upright, attached to the branch by your jumper.",
            "mild_failure": "The thread sticks to the drink. You are still upside down, but now with a drink.",
            "failure": "You web yourself to the hammock. It is a parcel now, and you are in it.",
            "critical_failure": "You web both trees, the table and your own face.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
