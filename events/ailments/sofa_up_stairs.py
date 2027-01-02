# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_ail_sofa_up_stairs [ailments/after_ail_sofa_up_stairs.py]: direct_from_the_top on a win (in 2 to 8 days)
#   after_ail_sofa_up_stairs_badly [ailments/after_ail_sofa_up_stairs_badly.py]: direct_from_the_top on a loss (in 2 to 8 days)
# --- End of story links ---

# The sofa and the stairs

EVENT = {
    "id": "ail_sofa_up_stairs",
    "title": "The Sofa and the Stairs",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 3,
    "description": "A neighbour has bought a huge sofa, as big as a small boat. It has to go up their stairs today, and they're looking hopefully at you.",
    "options": [
        {
            "label": "Take the bottom end",
            "description": "Lift with your pride.",
            "critical_success": "You practically carry it up alone. The street talks of it for weeks.",
            "success": "Up it goes, with only a little swearing.",
            "mild_success": "It gets there, slightly wedged.",
            "mild_failure": "Something in your back goes 'ping'.",
            "failure": "The sofa slides and traps you against the post at the bottom of the handrail.",
            "deadly": "Took the bottom end of a sofa on the stairs",
            "critical_failure": "The whole sofa comes down the stairs with you underneath it. It stops at the bottom, comfortably, and there it stays.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"health": -30},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_baker_the_sponge",
                                "option": "carry_one_end",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've carried a sponge the size of a wardrobe without denting the icing. A sofa is child's play.",
                    "failure": "You carry it as gently as a sponge. Sofas want a firmer hand, and this one slides back down on top of you.",
                }
            ],
        },
        {
            "label": "Direct from the top",
            "description": "Someone has to shout 'turn it'.",
            "critical_success": "Your instructions are flawless. You're asked to direct all future sofas.",
            "success": "You steer it in with calm authority.",
            "mild_success": "It goes in eventually, minus some paint.",
            "mild_failure": "You say 'left' when you mean right, for ten minutes.",
            "failure": "The sofa corners you on the landing and squashes your foot.",
            "critical_failure": "You step back to admire the angle and there's no more landing.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"health": -25, "social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_baker_the_sponge",
                                "option": "take_the_door_frame_off",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've done this with a sponge. One look and you have the door off, the sofa through and the door back on.",
                    "failure": "You suggest taking the door frame off, as an old hand. It's their door. The sofa stays in the hall and so does the frame.",
                }
            ],
        },
        {
            "label": "Invent a bad knee",
            "conduct": "shifty",
            "description": "Limp convincingly.",
            "critical_success": "Your performance is so good that they bring you cake while others lift.",
            "success": "They believe you and find someone else.",
            "mild_success": "They're not sure, but they let it go.",
            "mild_failure": "They saw you jogging yesterday. Awkward.",
            "failure": "You're caught out, and the whole street is unfriendly to you all week.",
            "critical_failure": "Limping theatrically, you trip over your own act and really do go down.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-M", "stress": 20, "health": "-S"},
        },
    ],
}
