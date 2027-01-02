# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_wait_phone_battery [waiting_rooms/after_wait_phone_battery.py]: start_a_conversation on a loss (in 2 to 8 days)
# --- End of story links ---

# Three Per Cent

EVENT = {
    "id": "wait_phone_battery",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Three Per Cent",
    "description": "You've been told the wait is 'just a few minutes'. Your phone is on three per cent and the only socket is behind the receptionist's ankles.",
    "options": [
        {
            "label": "Ask to use the socket",
            "description": "Politeness first.",
            "critical_success": "She lends you her own charger, her chair and the good password.",
            "success": "She sighs and plugs you in.",
            "mild_success": "You get four minutes before the kettle needs the socket.",
            "mild_failure": "She says it's for equipment only, then plugs in a lava lamp.",
            "failure": "You're now 'the charger one' and they all know.",
            "critical_failure": "While reaching past her, you unplug something important. The doors lock.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Watch the room instead",
            "description": "People did this before phones.",
            "critical_success": "You work out everyone's secrets like a great detective, and you're right about all of them.",
            "success": "You enjoy a silent drama between two people and one radiator.",
            "mild_success": "You count the ceiling tiles twice and get different numbers.",
            "mild_failure": "You're caught staring.",
            "failure": "Everyone stares back, in silence, for twenty minutes.",
            "critical_failure": "You make eye contact with a man who takes it as a proposal to share his life story.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "difficulty": "easy",
        },
        {
            "label": "Start a conversation",
            "description": "Out loud. To a person.",
            "critical_success": "The whole waiting room ends up swapping numbers and planning a picnic.",
            "success": "You make a friend for exactly one appointment. It's lovely.",
            "mild_success": "A decent chat until the word 'bunion'.",
            "mild_failure": "You say hello and they hide behind their magazine.",
            "failure": "People move seats.",
            "critical_failure": "You're asked to be quiet by a sign that wasn't there before.",
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "difficulty": "hard",
            "failure_effects": {"happiness": -20},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_coughing_man",
                                "option": "offer_him_a_lozenge",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It's the man you gave a lozenge to. He saves you a seat and talks all the way to your turn.",
                    "failure": "The only person who looks up is the man with the cough, and he has plenty to tell you.",
                },
            ],
        },
    ],
}
