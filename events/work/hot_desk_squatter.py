# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_hot_desk_squatter [work/after_work_hot_desk_squatter.py]: leave_a_polite_note on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Hot Desk Squatter

EVENT = {
    "id": "work_hot_desk_squatter",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Hot Desk Squatter",
    "description": (
        "The office now has hot desks, and everyone must book one each morning. Somebody has built a small nest of lamps, mugs and a framed picture of a lake on the best desk by the window.\n\n"
        "They have been there since Monday. Nobody knows who it is. A sign says: 'Back soon.'"
    ),
    "options": [
        {
            "label": "Move the nest and take the desk",
            "description": "Possession is nine tenths of the law, and you are holding a lamp.",
            "critical_success": "The desk is yours, and a note from the squatter reads 'Respect.' They leave a plant by way of tribute.",
            "success": "You take the desk and no one objects. The lake picture goes in a drawer, face up, out of kindness.",
            "mild_success": "You get the desk, but with a nagging feeling that you are being watched from a corner.",
            "mild_failure": "You move the nest and a mug falls. It smashes, and a note on the desk says 'That was my mother's'.",
            "failure": "The squatter turns up and takes the desk back in silence. They stare at you for a long while.",
            "critical_failure": "The squatter is the managing director. You are told, very kindly, to find another desk and a new attitude.",
            "checks": {"fitness": 1, "social": 1},
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"stress": "-S", "job_performance": "+S"},
        },
        {
            "label": "Leave a polite note",
            "description": "Very British. Very ineffective.",
            "critical_success": "The note is so polite that the squatter leaves a reply, an apology and a pack of biscuits. You become pen friends.",
            "success": "The squatter moves the nest the next day and leaves a thank-you note. It is a delicate victory.",
            "mild_success": "The squatter adds a second lamp and a cushion. They are, at least, acknowledging you.",
            "mild_failure": "The note is added to the nest. They have sellotaped it to the lake picture.",
            "failure": "The squatter writes back in a much better hand. You feel obscurely beaten.",
            "critical_failure": "The notes escalate into a ten-day correspondence, and the whole office reads along each morning.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Build your own nest",
            "description": "If you can't beat them, soft-furnish.",
            "critical_success": "Your nest is wonderful, with fairy lights and a kettle. People queue to join, and you are quietly crowned Head Nester.",
            "success": "Your nest is cosy and nobody questions it. By Friday you have two cushions and a small, loyal following.",
            "mild_success": "Your nest is fine, if a bit sad. A colleague asks if you are moving in, and you say you might.",
            "mild_failure": "Your nest tips over when someone brushes past. Half of it ends up in the bin, which is awkward.",
            "failure": "Facilities remove the nest as a fire hazard. A tag says 'Unclaimed Property', and it is yours.",
            "critical_failure": "Your fairy lights fuse the floor's plug sockets. The whole floor goes dark, and the squatter is not impressed.",
            "checks": {"happiness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "work_goose_intern"}],
                        "not_happened": [
                            {
                                "event": "work_goose_intern",
                                "option": "report_him_to_hr",
                                "outcome": ["big_win", "critical_failure"],
                            },
                            {"event": "work_goose_intern_reference"},
                        ],
                    },
                    "success": "You've watched a goose furnish a desk and learned from the best. By Friday you have a following.",
                    "mild_success": "A very good nest. The goose inspects it and removes one cushion for himself.",
                    "failure": "Facilities remove the nest. The goose's, next to it, is left strictly alone.",
                }
            ],
        },
        {
            "label": "Work from the kitchen",
            "description": "There is a kettle, a sofa and nobody looking.",
            "critical_success": "The kitchen is a haven. You get more done in two hours than in a week, and a surprise cake appears.",
            "success": "You settle at the kitchen table and have a calm, productive morning, with free tea.",
            "mild_success": "It is warm, if a bit noisy. You finish most of the task and eat two biscuits.",
            "mild_failure": "You get in the way of the lunch rush. A man asks, quite sincerely, if you work here.",
            "failure": "A colleague microwaves fish next to you. You get nothing done and smell of it for days.",
            "critical_failure": "The fridge door has been left open all week. You find what lives inside, and you write a short report.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "job_performance": "-XS"},
        },
    ],
}
