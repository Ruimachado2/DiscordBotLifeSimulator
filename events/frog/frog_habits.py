# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   frog_the_kiss [frog/the_kiss.py]: any option on a win (in 4 to 12 days)
# --- End of story links ---

# Human again, but some frog is left over.

EVENT = {
    "id": "frog_old_habits",
    "title": "Old Habits",
    "description": "You've been a person again for a while now. Mostly. But this morning you caught a fly, without using your hands, in front of the whole bus queue. Somebody is still staring. You still have the fly.",
    "once": True,
    "conditions": {"form": "human"},
    "after": [
        {
            "event": "frog_the_kiss",
            "option": "hop_home_to_your_partner",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "frog_the_kiss",
            "option": "wait_by_the_castle_for_royalty",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "frog_the_kiss",
            "option": "advertise_online",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "frog_the_kiss",
            "option": "find_the_witch_and_say_sorry",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "frog_the_kiss",
            "option": "ask_maestro_to_call_in_a_favour",
            "outcome": "win",
            "in_days": [4, 12],
        },
    ],
    "options": [
        {
            "label": "Carry on as if nothing happened",
            "description": "Chew. Swallow. Smile.",
            "critical_success": "You hold eye contact with such confidence that two of the queue try it themselves. You've started a craze.",
            "success": "Nobody dares mention it. Flawless.",
            "mild_success": "One woman moves away. The rest believe you.",
            "mild_failure": "A wing is stuck to your lip all morning.",
            "failure": "A child points and shouts 'frog!'. You flinch and hop.",
            "critical_failure": "You croak. Loudly. There's no coming back from the croak.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "stress": "-M",
            },
        },
        {
            "label": "Visit the old pond",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "frog_pond_choir",
                                "option": "sing_your_heart_out",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Maestro asks for one more solo. It comes out as a very human hum, and the pond is still moved.",
                    "failure": "The choir asks for your famous solo. All you have now is a deep human voice. They all jump in the water.",
                },
            ],
            "description": "See how everyone's doing.",
            "critical_success": "The whole pond turns out. You leave with your head held high and a lily in your buttonhole.",
            "success": "A nice afternoon on the bank. It's good to see them.",
            "mild_success": "They're polite, but you're one of the big ones now.",
            "mild_failure": "They don't recognise you and all jump in.",
            "failure": "You try to sit on a lily pad. It is not strong enough for that.",
            "critical_failure": "A heron recognises you. You run like you've never run.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "sets": {
                "rep": {
                    "frogs": "+1",
                },
            },
        },
        {
            "label": "See a doctor",
            "description": "There may be a cream.",
            "critical_success": "The doctor was a toad for a while herself. She fixes you in one visit and does not charge.",
            "success": "A course of human lessons does the job.",
            "mild_success": "She says it'll wear off. Mostly.",
            "mild_failure": "She's fascinated and invites some students.",
            "failure": "She prescribes not licking things. You find that very hard.",
            "critical_failure": "She writes you up in a journal, with photographs.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "health": "+M",
                "stress": "-M",
            },
        },
        {
            "label": "Take up fly catching professionally",
            "description": "Play to your strengths.",
            "critical_success": "Every café in town hires you. No more flies, and a very good day rate.",
            "success": "A bakery pays you to sit in the window. Easy money.",
            "mild_success": "You clear one kitchen. They pay you to leave.",
            "mild_failure": "You're full before lunch.",
            "failure": "You catch a wasp.",
            "critical_failure": "The health inspectors have never seen anything like it, and never want to again.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "money": "+M",
            },
        },
    ],
}
