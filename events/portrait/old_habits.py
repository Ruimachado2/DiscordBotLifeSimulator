# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   portrait_climb_out [portrait/climb_out.py]: any option except stay_up_there on a win (in 4 to 12 days)
#   portrait_swap_places [portrait/swap_places.py]: any option except let_him_just_look on a win (in 4 to 12 days)
# --- End of story links ---

# Human again, and back at the museum on a ticket.

EVENT = {
    "id": "portrait_old_habits",
    "title": "Back in Room Two",
    "conditions": {"form": "human"},
    "after": [
        {
            "event": "portrait_swap_places",
            "option": "take_him_up_on_it",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "portrait_swap_places",
            "option": "warn_him_about_it_honestly",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "portrait_climb_out",
            "option": "climb_down_the_wall",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "portrait_climb_out",
            "option": "borrow_a_ladder_from_another_painting",
            "outcome": "win",
            "in_days": [4, 12],
        },
        {
            "event": "portrait_climb_out",
            "option": "paint_yourself_a_door",
            "outcome": "win",
            "in_days": [4, 12],
        },
    ],
    "once": True,
    "description": "You've bought a ticket like everybody else. You could find the place on the wall where you used to hang with your eyes shut.\n\nThe duchess is looking straight ahead, as she's meant to. But her fan is shaking.",
    "options": [
        {
            "label": "Tell her the news from outside",
            "description": "Quietly. Pretend to read the label.",
            "critical_success": "She drops her fan. It lands at your feet, real and warm. When you look up, she's holding another.",
            "success": "Her fan stops shaking. By the time you've finished, the whole wall is leaning very slightly towards you.",
            "mild_success": "You see one eyebrow go up. It's enough.",
            "mild_failure": "She can't answer until closing. It's a bit one-sided.",
            "failure": "A tour group stops to listen, and somebody takes notes.",
            "critical_failure": "You forget to be quiet. You're walked out by the elbow, still telling her.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Stand where you used to hang",
            "key": "stand_in_front_of_the_pale_square",
            "description": "It's a good wall.",
            "critical_success": "You stand so well that a crowd gathers. Then you walk off, and they *clap*.",
            "success": "It's strange how small your place was, and how much happened in it.",
            "mild_success": "You stand very straight for a bit. It does your back good.",
            "mild_failure": "You catch yourself holding in your stomach.",
            "failure": "Two people walk round you to read the label, and are disappointed.",
            "critical_failure": "Someone asks how much you are.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "portrait_swap_places",
                                "option": "take_him_up_on_it",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "He's still up there in your place, with his shoulders down. It's strange how small your place was, and how much happened in it.",
                    "failure": "Two people walk round you to read his label, and are delighted with him.",
                }
            ],
            "checks": {"stress": -1},
            "effects": {"stress": "-L"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Check on the lemon",
            "description": "You never said goodbye.",
            "critical_success": "The label's been changed. It says 'Lemon, Contented'. Nobody on the staff remembers doing it.",
            "success": "You're almost sure it has turned its good side towards the bench where you sit.",
            "mild_success": "It's still there, still half, still cross. That's something.",
            "mild_failure": "It won't look at you.",
            "failure": "It's been lent to a museum in Belgium. You feel worse about this than you expected.",
            "critical_failure": "It squirts you, right through the glass. Nobody in the room can explain it.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S"},
            "difficulty": "easy",
        },
    ],
}
