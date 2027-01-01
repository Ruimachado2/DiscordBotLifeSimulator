# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   allot_frog_thanks [allotments/frog_thanks.py]: join_the_frogs on a win (in 3 to 9 days)
# --- End of story links ---

# The Pond on Plot Nine

EVENT = {
    "id": "allot_frog_pond",
    "title": "The Pond on Plot Nine",
    "description": (
        "The committee wants the old pond on Plot 9 filled in for more parking. "
        "About two hundred frogs have gathered round it with what can only be called placards."
    ),
    # The committee can't fill in a pond that's already gone.
    "conditions": {
        "not_happened": [
            {"event": "allot_frog_pond", "option": "help_fill_it_in", "outcome": "big_win"},
            {"event": "allot_frog_pond", "option": "join_the_frogs", "outcome": "failure"},
            {"event": "allot_frog_pond", "option": "propose_a_compromise", "outcome": "failure"},
        ]
    },
    "options": [
        {
            "label": "Join the frogs",
            "description": "Sit down among them.",
            "critical_success": "The pond is saved, and the frogs make you an honorary damp person with a lily-pad sash.",
            "success": "The committee backs down rather than move you. The frogs are delighted.",
            "mild_success": "Half the pond is saved. The frogs accept it, for now.",
            "mild_failure": "You sit in the pond by mistake. The protest carries on around you.",
            "failure": "The pond goes anyway and the frogs feel you could have done more.",
            "critical_failure": "You tread on the frogs' banner, and on their spokesman's foot. Uproar.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "sets": {"rep": {"frogs": "+1"}},
            "failure_sets": {"rep": {"frogs": "-1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_frog_thanks",
                                "option": "ask_them_in",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Three frogs who've had a bath at yours shuffle up to make room. The committee backs down rather than move you.",
                    "failure": "The pond goes anyway, and three frogs who've had a bath at yours won't look at you.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wx_ditch_opening",
                                "option": "make_a_speech",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Frogs who heard your speech at the ditch shuffle up to make room. The committee backs down rather than move you.",
                    "failure": "The pond goes anyway. A frog says your speech at the ditch had a much better middle.",
                },
                {
                    "conditions": {"rep": {"frogs": {"min": 4}}},
                    "success": "Word of your past kindness has spread. The frogs carry you to the front and the committee folds.",
                },
            ],
        },
        {
            "label": "Help fill it in",
            "description": "Parking is parking.",
            "critical_success": "You shift the soil in record time and the committee gives you the first space, in gold paint.",
            "success": "Job done. The chairman shakes your hand and slips you a little something.",
            "mild_success": "You fill in one end before your conscience and your back give up.",
            "mild_failure": "The frogs dig it out as fast as you fill it.",
            "failure": "You wake to find the pond has moved to your own doorstep.",
            "critical_failure": "Every frog in town now knows your name and where you sleep.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "sets": {"rep": {"frogs": "-2"}},
            "failure_sets": {"rep": {"frogs": "-2"}},
        },
        {
            "label": "Propose a compromise",
            "description": "A very small car park and a very small pond.",
            "critical_success": "Your plan pleases everyone, which has never happened before on this site.",
            "success": "Both sides grumble and agree. A triumph.",
            "mild_success": "They agree to talk again, which is something.",
            "mild_failure": "Now both sides want you to host their half.",
            "failure": "Your diagram is read upside down and the pond becomes the car park.",
            "critical_failure": "The frogs and the committee unite for the first time, against you.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+M"},
            "critical_failure_effects": {"social": -35},
        },
    ],
}
