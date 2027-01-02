# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wed_goose_invitation [weddings/goose_invitation.py]: go_in_your_best_hat on a win (in 6 to 14 days)
# --- End of story links ---

# An Egg at the Pond

EVENT = {
    "id": "wed_goose_egg",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "wed_goose_invitation",
        "option": "go_in_your_best_hat",
        "outcome": "win",
        "in_days": [6, 14],
    },
    "once": True,
    "title": "An Egg at the Pond",
    "description": "The couple from the pond have an egg. A very precisely folded card asks whether, having turned up in a hat, you would mind sitting with it for an hour.",
    "options": [
        {
            "label": "Sit very still beside it",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_outranked_goose",
                                "option": "give_it_a_sensible_order",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The father goose seems to know about your medal. He salutes, and you're thanked with a polished stone.",
                    "failure": "You sneeze on the egg. Medal or no medal, it is taken personally.",
                }
            ],
            "description": "Do not, under any circumstances, sit on it.",
            "critical_success": "It hatches while you're there. The gosling looks at the hat, "
            "then at you, and every goose in town bows for a week.",
            "success": "A peaceful hour. You're thanked with a polished stone and a long nod.",
            "mild_success": "Your legs go numb, but you never move.",
            "mild_failure": "You doze off and are woken by a hiss.",
            "failure": "You sneeze on the egg. It is taken personally.",
            "critical_failure": "You wander off for a snack and return to the whole family "
            "waiting.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"geese": "+2"}},
        },
        {
            "label": "Read it a story",
            "description": "It's never too early.",
            "critical_success": "The egg rocks at all the good bits. You're asked to come every "
            "week, and bring the hat.",
            "success": "A lovely story. The mother goose listens to the end.",
            "mild_success": "You do the voices. One voice is a bad idea.",
            "mild_failure": "You pick a story with a fox in it.",
            "failure": "The father goose reads over your shoulder and hisses at the plot.",
            "critical_failure": "You've brought a cookery book. It falls open at the omelettes.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"social": "-S"},
            "standing": {"failure": {"geese": "-1"}, "success": {"geese": "+1"}},
        },
        {
            "label": "Send your hat instead",
            "description": "It's the hat they really know.",
            "critical_success": "The hat is a huge success. They hatch the egg in it and return "
            "it with their highest thanks.",
            "success": "The hat does a splendid job and comes back warm.",
            "mild_success": "The hat comes back with a feather in it.",
            "mild_failure": "The hat is not considered company.",
            "failure": "The hat comes back in pieces.",
            "critical_failure": "They keep the hat and come round for the matching one.",
            "effects": {"stress": "-S"},
            "difficulty": "easy",
        },
        {
            "label": "Order some goose guards",
            "key": "order_up_a_guard",
            "description": "You've given orders to geese before.",
            "critical_success": "Forty geese ring the pond in perfect order. The parents are very moved and lay a polished stone at your feet.",
            "success": "A smart sentry takes over and you're praised for your leadership.",
            "mild_success": "A sentry arrives, eventually, and eats your biscuits.",
            "mild_failure": "The sentry wants to see the medal again, and again.",
            "failure": "The parents say they asked for you, not the army.",
            "critical_failure": "Forty geese arrive and nobody can get near the egg, including its mother.",
            "conditions": {
                "happened": [
                    {
                        "event": "thrift_outranked_goose",
                        "option": "give_it_a_sensible_order",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_failure": {"geese": "-1"}, "critical_success": {"geese": "+1"}},
        },
    ],
}
