# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_school_haunted_photocopier [school/after_school_haunted_photocopier.py]: sell_the_copies on a win (in 2 to 8 days)
#   after_school_haunted_photocopier_badly [school/after_school_haunted_photocopier_badly.py]: sell_the_copies on a loss (in 2 to 8 days)
# --- End of story links ---

# The Photocopier Only Copies You

EVENT = {
    "id": "school_haunted_photocopier",
    "stages": ["teen"],
    "title": "The Photocopier Only Copies You",
    "description": (
        "The school photocopier has stopped copying worksheets. Whatever you "
        "put in, out comes a picture of your face, looking surprised.\n\n"
        "There are now four thousand of them. The head teacher wants a word. "
        "The photocopier, warm and humming, seems very pleased with itself."
    ),
    "options": [
        {
            "label": "Have a long talk with the photocopier",
            "key": "have_a_heart_to_heart_with_the_photocopier",
            "description": "It clearly admires you. Find out why.",
            "critical_success": "It just wanted a friend. It now prints your homework, perfectly, before you've done it. The appliances of the town hear of your kindness.",
            "success": "You talk it through. It agrees to copy worksheets again, with a tiny drawing of you in the corner.",
            "mild_success": "It goes back to work, but sighs loudly every time someone else uses it.",
            "mild_failure": "It takes your chat as encouragement and prints a life-size poster of you for the sports hall.",
            "failure": "It feels rejected and jams forever. Everyone knows whose fault it is.",
            "critical_failure": "It prints your face on every exam paper in the county. You are now the most recognised teenager in Britain, for all the wrong reasons.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "sets": {"rep": {"appliances": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "school_science_fair", "option": "build_a_robot"}],
                        "not_happened": [
                            {"event": "school_robot_rebellion", "option": "switch_it_off"},
                            {"event": "school_robot_rebellion", "option": "run_away"},
                        ],
                    },
                    "success": "It has heard from your science fair robot that you're all right. It agrees to copy worksheets, with a tiny drawing of you in the corner.",
                    "mild_success": "It asks after the robot before anything else, and then grudgingly gets back to work.",
                    "failure": "It has heard things from your science fair robot. It feels rejected and jams forever.",
                }
            ],
        },
        {
            "label": "Sell the copies",
            "description": "Signed portraits, a pound each.",
            "critical_success": "Your face becomes a collector's item. You sell out by lunch and someone tattoos it on their arm.",
            "success": "You sell a few hundred copies. People use them as dartboards, but money is money.",
            "mild_success": "You sell twelve, mostly to your nan.",
            "mild_failure": "Nobody buys any. You're left with four thousand pictures of your own disappointed face.",
            "failure": "The head teacher confiscates them and fines you for the paper.",
            "critical_failure": "The copies are declared a fire hazard. The fire brigade use your face to light a bonfire.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"money": "-XS"},
        },
        {
            "label": "Unplug it",
            "description": "It's a machine. Machines have plugs.",
            "critical_success": "It goes quiet with a contented whirr. The next morning it's copying worksheets like nothing happened.",
            "success": "Off. Done. Nobody mentions the faces again.",
            "mild_success": "It goes off, but turns itself back on at 3 a.m. to print one last face. A small one.",
            "mild_failure": "It's not plugged in. It never was. The caretaker goes very pale.",
            "failure": "It gives you a nasty static shock and prints a picture of you looking shocked.",
            "critical_failure": "The photocopier grabs your tie and copies you. There are two of you now, and the other one is better at maths.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"health": "-M"},
            "failure_sets": {"rep": {"appliances": "-1"}},
        },
        {
            "label": "Blame someone else",
            "conduct": "shifty",
            "description": "Point at the boy who is always near the photocopier.",
            "critical_success": "The head teacher believes you, the boy confesses to something completely different, and you get a commendation.",
            "success": "It works. Nobody suspects you, even though it's your face.",
            "mild_success": "The head teacher half believes you. You both get a warning.",
            "mild_failure": "The head teacher holds up a copy of your face and raises an eyebrow. Fair point.",
            "failure": "You're caught lying and get a week of detention, copying lines. By hand.",
            "critical_failure": "The photocopier, hurt, prints a written confession in your handwriting. Expelled for a day.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": 20, "social": "-S"},
        },
    ],
}
