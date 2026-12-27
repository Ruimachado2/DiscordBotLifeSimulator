# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_volunteer_sign_up [museum/volunteer_sign_up.py]: sign_up on a win (in 2 days)
# May book:
#   mus_maureen_keith_cake [museum/maureen_keith_cake.py]: broker_a_peace on a win (in 5 to 12 days)
# --- End of story links ---

# The Great Rota Dispute

EVENT = {
    "id": "mus_rota_war",
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Great Rota Dispute",
    "description": "Two days into your volunteering, the rota has been altered in three colours of ink. Maureen and Keith both claim the Saturday morning shift, and both are looking at you.",
    "after": {
        "event": "mus_volunteer_sign_up",
        "option": "sign_up",
        "outcome": "win",
        "in_days": 2,
    },
    "options": [
        {
            "label": "Broker a peace",
            "description": "Everyone gets alternate Saturdays.",
            "critical_success": "Your rota is so fair that it gets laminated and hung beside the exhibits.",
            "success": "Maureen and Keith shake hands. Keith only squeezes a bit.",
            "mild_success": "They agree until Easter.",
            "mild_failure": "Now they're united, against you.",
            "failure": "You double-book yourself for every Sunday until you die.",
            "critical_failure": "Both resign, loudly. You are now the museum.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "+XS",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_cleaning_rota_war",
                                "option": "write_your_own_rota",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've written a rota for a student kitchen. Maureen and Keith are easy after that.",
                    "failure": "You draw them the little pictures that worked on your flatmates. You double-book yourself for every Sunday until you die.",
                }
            ],
        },
        {
            "label": "Take Saturday yourself",
            "description": "Nobody can fight over what's gone.",
            "critical_success": "Saturday turns out to be cake day. Now you know why they wanted it.",
            "success": "You quietly have a lovely shift while they glare through the window.",
            "mild_success": "You get Saturday, and the job of unblocking the gents.",
            "mild_failure": "Maureen stops speaking to you. Keith never stops.",
            "failure": "Both arrive anyway and supervise you for six hours.",
            "critical_failure": "They report you to the Committee. There is a hearing. There are minutes.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+S",
                "stress": "+S",
            },
        },
        {
            "label": "Blame the last volunteer",
            "conduct": "shifty",
            "description": "They aren't here to object.",
            "critical_success": "The last volunteer turns out to have been universally loathed. You're a hero for saying so.",
            "success": "Everyone agrees it was all Clive. Peace returns.",
            "mild_success": "They blame Clive for a while, then get bored.",
            "mild_failure": "Clive was Keith's best mate. Frosty.",
            "failure": "Clive walks in halfway through your speech.",
            "critical_failure": "Clive is the chairman now. Your lanyard is taken off you in silence.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-S",
                "social": "+XS",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
    ],
}
