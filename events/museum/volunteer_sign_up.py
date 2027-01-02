# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   mus_rota_war [museum/rota_war.py]: sign_up on a win (in 2 days)
# --- End of story links ---

# Volunteers Wanted, Apparently

EVENT = {
    "id": "mus_volunteer_sign_up",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Helpers Wanted, Apparently",
    "description": "A card in the window of the town museum says VOLUNTEERS WANTED, people to help for free. Underneath, smaller and in a different pen: URGENTLY. NO QUESTIONS.",
    "options": [
        {
            "label": "Sign up",
            "description": "How hard can a small museum be?",
            "critical_success": "The museum manager cries with relief and gives you the best name badge cord. Nobody has worn it since 1998.",
            "success": "You are in. You get a badge, a place on the timetable and first go at the biscuit tin.",
            "mild_success": "You're in, on trial. Your lanyard says VISITOR with the word crossed out.",
            "mild_failure": "The form is nine pages long. You give up at your blood group.",
            "failure": "You fail the interview on the question about moths.",
            "critical_failure": "You lean on a display case during the interview. The museum will not be calling.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "sets": {
                "flags": [
                    "mus_volunteer",
                ],
                "rep": {
                    "neighbours": "+1",
                },
            },
            "conditions": {
                "flags": [
                    "-mus_volunteer",
                ],
            },
        },
        {
            "label": "Just have a look round",
            "description": "Commitment is a big word.",
            "critical_success": "You spot that the Roman sandal is a size nine slipper. The curator swears you to secrecy and shakes your hand warmly.",
            "success": "A pleasant hour among thimbles. You leave knowing far more about thimbles.",
            "mild_success": "Half the rooms are shut, but the thimbles are open for business.",
            "mild_failure": "An elderly guide adopts you and you miss your afternoon.",
            "failure": "You sneeze on the fossil. You have to fill in a form for that.",
            "critical_failure": "You get locked in the Victorian kitchen over lunch. Nobody hurries.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+XS",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_your_display",
                                "option": "give_a_stirring_talk",
                                "outcome": "critical_failure",
                            }
                        ]
                    },
                    "success": "A pleasant hour. You visit your spoon's grate twice and tell a stranger it's yours.",
                    "mild_success": "Half the rooms are shut, including the one with your grate.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_donate_junk",
                                "option": "donate_the_spoon",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "A pleasant hour. You visit your spoon twice and tell a stranger it's yours.",
                    "mild_success": "Half the rooms are shut, including the one with your spoon.",
                },
            ],
        },
        {
            "label": "Keep walking",
            "description": "You've seen that sort of card before.",
            "critical_success": "You walk on and find a much nicer bench than you knew existed.",
            "success": "You walk on, no more obliged than you were this morning.",
            "mild_success": "You walk on, only slightly guilty.",
            "mild_failure": "The curator waves through the window. You wave back and feel awful.",
            "failure": "The curator comes out and follows you to the end of the road, holding the form.",
            "critical_failure": "You trip over the museum's advert board while pretending not to see it. They all saw.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
