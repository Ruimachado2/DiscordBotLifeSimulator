# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_cast_alien_favourite_earthling [cast/after_cast_alien_favourite_earthling.py]: choose_the_health_voucher on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# A fond Znarf nominates the character for an award. Only before the street war.

EVENT = {
    "id": "cast_alien_favourite_earthling",
    "title": "Earthling of the Quarter",
    "weight": 2,
    "conditions": {
        "cast": {"alien": {"min": 3}},
        "not_happened": [{"event": "war_arrival"}],
    },
    "once": True,
    "description": "{alien} arrives wearing a sash and carrying a second sash. 'I have nominated you for Earthling of the Quarter,' they say, trembling slightly. 'You have won. There was one nomination.'",
    "options": [
        {
            "label": "Make a gracious speech",
            "description": "To an audience of one.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_alien_doorstep_study",
                                "outcome": "win",
                                "option": "answer_the_questions",
                            },
                        ],
                    },
                    "success": "You thank them for all nine hundred questions. You get the sash, the prize envelope and a warm three-handed hug.",
                    "failure": "You can't think what to say, and {alien} fills the silence with question nine hundred and one.",
                },
            ],
            "critical_success": "{alien} weeps from every eye and hands you the prize envelope, which is far fatter than usual.",
            "success": "A fine speech. You get the sash, the envelope and a warm three-handed hug.",
            "mild_success": "A short speech. The envelope is thin but sincere.",
            "mild_failure": "You thank the wrong planet.",
            "failure": "You can't think what to say, and {alien} fills the silence by reading the rules.",
            "critical_failure": "You make a joke about the sash. {alien} made it by hand.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+S"},
            "sets": {"cast": {"alien": "+1"}},
            "failure_sets": {"cast": {"alien": "-1"}},
        },
        {
            "label": "Choose the health voucher",
            "description": "One free tune-up in the saucer.",
            "critical_success": "You step out feeling as if you've had a fortnight's sleep and a new pair of knees.",
            "success": "A warm blue light, a polite beep and you feel splendid.",
            "mild_success": "Your aches are a bit better. Your hair smells of pencils.",
            "mild_failure": "The voucher is only valid for ears. Your ears feel great.",
            "failure": "The machine is set for a different species and you come out queasy.",
            "critical_failure": "The tune-up runs backwards. You creak for days.",
            "checks": {"health": 1},
            "effects": {"health": "+L", "stress": "-M"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Share the prize with the street",
            "conduct": "kind",
            "description": "Sashes for all.",
            "critical_success": "{alien} finds enough sashes for everyone. There is a party and you are its guest of honour.",
            "success": "The neighbours are baffled and then delighted. {alien} takes notes on generosity.",
            "mild_success": "A few neighbours come out. It's a nice ten minutes.",
            "mild_failure": "Nobody comes to the door. You and {alien} wear two sashes each.",
            "failure": "Somebody complains about the saucer's parking and it spoils the mood.",
            "critical_failure": "The sashes are alive. The street will not forget this.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"neighbours": "+1"}, "cast": {"alien": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Turn it down modestly",
            "description": "Surely somebody else deserves it.",
            "critical_success": "{alien} is so impressed by how modest you are that they give you a second prize for it, with coins.",
            "success": "{alien} understands, and keeps your sash safe in case you change your mind.",
            "mild_success": "{alien} leaves the sash on the step, just in case.",
            "mild_failure": "{alien} goes away to work out what they did wrong.",
            "failure": "{alien} takes it personally. The second sash droops all the way home.",
            "critical_failure": "{alien} has to file a Refusal of Honour, which takes all afternoon at your table.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "failure_sets": {"cast": {"alien": "-2"}},
        },
    ],
}
