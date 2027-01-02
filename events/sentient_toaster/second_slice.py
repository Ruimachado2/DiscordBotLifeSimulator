# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   toaster_burglar_apprentice [sentient_toaster/burglar_apprentice.py]: let_crumbles_take_them_on on a big win (in 5 to 14 days)
# --- End of story links ---

# The Trial Breakfast

EVENT = {
    "id": "toaster_second_slice",
    "title": "The Trial Breakfast",
    "description": "Crumbles' reformed pupil is ready for their biggest test yet: breakfast for the whole street, in your kitchen. They have brought their own apron. Crumbles has brought a red pen.",
    "after": {
        "event": "toaster_burglar_apprentice",
        "option": "let_crumbles_take_them_on",
        "outcome": "big_win",
        "in_days": [5, 14],
    },
    "once": True,
    "conditions": {"flags": ["pet_toaster"], "pets": {"min": 1}},
    "options": [
        {
            "label": "Be the first customer",
            "description": "Napkin tucked in.",
            "critical_success": "Perfect from crust to butter. The street queues round the block and insists on paying you for the venue.",
            "success": "Lovely toast. Crumbles gives seven out of ten, its highest ever.",
            "mild_success": "Good on one side.",
            "mild_failure": "You chew for a very long time, smiling.",
            "failure": "Charcoal, served with real hope.",
            "critical_failure": "The smoke alarm, the neighbours and the fire brigade all come to breakfast.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-XS"},
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Wait on the tables",
            "description": "Somebody has to.",
            "critical_success": "Not a cup spilt, and the street votes it the best morning of the year.",
            "success": "Brisk, friendly and only one mix-up with the jam.",
            "mild_success": "You're very, very busy.",
            "mild_failure": "Number six gets number seven's eggs.",
            "failure": "A tray goes over the lot.",
            "critical_failure": "You slip on the butter and knock over everyone who is eating.",
            "checks": {"fitness": 1},
            "effects": {"social": "+M", "fitness": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Calm Crumbles down",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "play_critics_play",
                                "option": "give_your_honest_opinion",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've handled an easily upset author before. Crumbles puts the red pen away until lunch.",
                    "failure": "You try what worked on the critic. Crumbles is not a critic, and fails the pupil for the napkins.",
                }
            ],
            "description": "It takes marking seriously.",
            "critical_success": "Crumbles admits it is proud, and glows a soft gold all day.",
            "success": "It puts the red pen away until lunch.",
            "mild_success": "It marks quietly, muttering.",
            "mild_failure": "It marks out loud.",
            "failure": "It fails the pupil for the napkins.",
            "critical_failure": "It is so cross that it fires the marmalade jar lid across the room.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
