# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_admin_planning_permission_hat [bureaucracy/after_admin_planning_permission_hat.py]: wear_a_normal_hat on a win (in 2 to 8 days)
# --- End of story links ---

# Planning Permission for a Hat

EVENT = {
    "id": "admin_planning_permission_hat",
    "title": "Planning Permission for a Hat",
    "description": (
        "You've bought a magnificent tall hat. The next morning, a "
        "council letter arrives: your hat is more than two storeys high "
        "and counts as a 'temporary structure'.\n\n"
        "You need planning permission, a structural survey and the "
        "approval of every neighbour whose view of the hills it blocks."
    ),
    "stages": ["young_adult", "adult"],
    "options": [
        {
            "label": "Apply for planning permission",
            "description": "Fill in the forms. Wear the hat to the meeting.",
            "critical_success": "The planning committee loves the hat so much that it's listed as a local landmark. Tourists come to see you wear it.",
            "success": "Permission granted, on the condition that you add a little light on top for low-flying aircraft.",
            "mild_success": "Permission granted for a hat 'no taller than the bus shelter'. You trim it.",
            "mild_failure": "The committee asks for a hat survey. The surveyor is very thorough and very expensive.",
            "failure": "Refused. The hat must be removed by order of the council. They send a crane.",
            "critical_failure": "The council puts a demolition order on the hat. It's carried out while you're wearing it.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+L", "social": "+M", "money": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"council": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "admin_shadow_permit",
                                "option": "apply_for_the_permit",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your shadow is already on file. The clerk adds the hat to it and grants both, with a little light on top.",
                    "failure": "The planning officer checks your shadow file. Hat and shadow together break a height limit. In comes the crane.",
                },
            ],
        },
        {
            "label": "Win over the neighbours",
            "description": "Door to door, hat in hand.",
            "critical_success": "Every neighbour signs, and they all buy tall hats too. Your street becomes known as Hat Lane.",
            "success": "You charm the whole street. Even the man at number six, who hates everything, signs.",
            "mild_success": "Most of them sign. The lady at number nine wants to wear it on Sundays.",
            "mild_failure": "The neighbours sign, but only if you mow all their lawns. In the hat.",
            "failure": "The neighbours start a petition against the hat. It gets a thousand signatures, some from abroad.",
            "critical_failure": "Your neighbour's ex-husband turns out to be the head of planning. The hat is now personal.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Make the hat even taller",
            "description": "If they want a fight, they'll get a fight.",
            "critical_success": "The hat reaches the clouds. Scientists borrow it to study the weather. The council gives up and grants permission.",
            "success": "The hat is now three storeys. The council can't decide which department it belongs to and leaves you alone.",
            "mild_success": "It's taller, but leans a bit. People think it's on purpose.",
            "mild_failure": "The hat catches the wind and carries you two streets over.",
            "failure": "The hat collapses on a parked car. The car belongs to the planning officer.",
            "critical_failure": "The hat is struck by lightning. You're fine, but the hat is now a charred chimney and you're fined for it.",
            "checks": {"happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "+S"},
            "failure_effects": {"health": -20, "money": "-S"},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Wear a normal hat",
            "description": "A sensible flat cap. You give up, but your head is warm.",
            "critical_success": "The flat cap suits you so well that people stop you to compliment it. You feel like a new person.",
            "success": "The flat cap is comfy and no paperwork is needed. You feel oddly at peace.",
            "mild_success": "The cap's fine. A bit sad, but fine.",
            "mild_failure": "The council writes to ask whether your flat cap needs a parking permit.",
            "failure": "You miss the tall hat terribly. You look at it every evening in the cupboard.",
            "critical_failure": "The tall hat runs away from home. You see it on the news, in a parade, with someone else.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
    ],
}
