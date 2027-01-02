# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_cast_dragon_grudge_inspection [cast/after_cast_dragon_grudge_inspection.py]: sit_it_out on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# A dragon with a grudge inspects far more closely than he needs to.

EVENT = {
    "id": "cast_dragon_grudge_inspection",
    "title": "A Very Thorough Inspection",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 2,
    "conditions": {"cast": {"dragon": {"max": -2}}},
    "description": "{dragon} is back, and he has brought a magnifying glass, a folding stool and sandwiches for several days.\n\n'Purely routine,' he says, not looking at all routine. 'We shall begin with your sock drawer.'",
    "options": [
        {
            "label": "Apologise properly",
            "description": "Mean it, or look as if you do.",
            "critical_success": "Your apology is so lovely that he asks for it in writing and puts it in a frame. All is forgiven.",
            "success": "He sniffs, folds up the stool and admits he may have been a touch prickly.",
            "mild_success": "He accepts part of it and only inspects the one drawer.",
            "mild_failure": "He says apologies go on a form, and he has no forms with him.",
            "failure": "He thinks you're being sarcastic and unwraps the first sandwich.",
            "critical_failure": "You get his title wrong halfway through. He fines you for it.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-M"},
            "sets": {"cast": {"dragon": "+3"}},
            "failure_sets": {"cast": {"dragon": "-1"}},
        },
        {
            "label": "Have everything in order",
            "description": "Label the socks.",
            "critical_success": "Your sock drawer is so well kept that he has to sit down. He owes you a rebate, and pays it with a pained face.",
            "success": "He finds nothing at all and leaves with all his sandwiches.",
            "mild_success": "He finds one odd sock, notes it and goes.",
            "mild_failure": "He finds a coin in a coat pocket and takes it as tax.",
            "failure": "He finds errors in things you didn't know could have errors, and bills you.",
            "critical_failure": "He examines a receipt so closely that it catches fire, and then charges you for losing it.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-M"},
            "sets": {"cast": {"dragon": "+1"}},
        },
        {
            "label": "Give him something shiny",
            "description": "A biscuit tin lid, buffed to a mirror.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_dragon_courtesy_call",
                                "outcome": "win",
                                "option": "admire_his_medals",
                            },
                        ],
                    },
                    "success": "He remembers somebody who asked nicely about every medal. He tucks the lid under his wing and calls the matter closed.",
                    "failure": "'You liked my medals once,' he says sadly, 'and now you bring me tin.' He fines you.",
                },
            ],
            "critical_success": "He sees his own face in it and is lost for words. The inspection is over and the grudge with it.",
            "success": "He tucks it under his wing and agrees that things seem broadly in order.",
            "mild_success": "He keeps the lid and shortens the visit.",
            "mild_failure": "He keeps the lid and carries on exactly as before.",
            "failure": "He calls it a bribe, keeps it as evidence and fines you.",
            "critical_failure": "He calls it a bribe made of tin, which is worse. The fine is large.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "sets": {"cast": {"dragon": "+2"}},
            "failure_sets": {"cast": {"dragon": "-1"}},
        },
        {
            "label": "Sit it out",
            "description": "He has to go home some time.",
            "critical_success": "You wait longer than a dragon can. After three days he shakes your hand with respect.",
            "success": "He runs out of sandwiches and goes home.",
            "mild_success": "He leaves eventually, with your afternoon and most of your patience.",
            "mild_failure": "He has more sandwiches than you thought.",
            "failure": "He stays so long that you can't sleep for the smoke.",
            "critical_failure": "He dozes off and snores. You're in the chair directly opposite. He wakes to a neat pile of ash and asks it for a receipt.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": -15},
            "deadly": "Toasted by a snoring tax inspector",
        },
        {
            "label": "Show him your course certificate",
            "description": "Framed. Stamped. Irresistible.",
            "conditions": {
                "flags": [
                    "course_certificate",
                ],
            },
            "critical_success": "He is so impressed by the stamp that he apologises, folds his stool and refunds you something from 1998.",
            "success": "He reads every word, respects a qualified person and goes home.",
            "mild_success": "He checks it for errors for an hour, then leaves.",
            "mild_failure": "He asks what you claimed for the course.",
            "failure": "He finds a spelling mistake on it and is delighted.",
            "critical_failure": "He breathes on it to test the ink. There is no more certificate, and he fines you for not having one.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "dragon": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "dragon": "-1",
                },
            },
        },
    ],
}
