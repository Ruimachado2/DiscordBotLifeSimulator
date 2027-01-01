# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_first_strike [street_war/war_first_strike.py]: call_a_peace_summit (next day)
# Always books:
#   war_leak [street_war/war_leak.py]: any option (next day)
# --- End of story links ---

# The Street War, part three, diplomat (after war_first_strike, "Call a peace
# summit"): the talks happen in the character's front room. Leads to war_leak.

EVENT = {
    "id": "war_summit",
    "title": "The Peace Summit (In Your Lounge)",
    "description": (
        "Your lounge has never been so full. Mr Pemberton and four councillors sit on the "
        "sofa. Znarf and three aliens sit on the floor, because the sofa is 'a lot'. "
        "Between them is the coffee table, and on the coffee table is a plate of "
        "biscuits that everyone is pretending not to look at.\n\n"
        "Somebody coughs. Somebody coughs back. Somebody says, 'Well?' and everyone "
        "looks at you."
    ),
    "followup_only": True,
    "conditions": {"flags": ["war_diplomat"]},
    "options": [
        {
            "label": "Draw up a seating plan",
            "description": "It's the first rule of diplomacy. And of weddings.",
            "critical_success": "The seating plan is perfect. Nobody next to anybody they hate, and the biscuits are in reach of the shy ones. Both sides want to hire you.",
            "success": "The seating plan works. People sit where they're told. For two hours, there's talk and no shouting.",
            "mild_success": "The seating plan works, apart from one alien who sits in the fish tank.",
            "mild_failure": "You put Mr Pemberton next to the alien who took his swan. It's a short summit.",
            "failure": "The seating plan is the first thing anyone argues about. You are blamed for 'table four'.",
            "critical_failure": "Someone sits in the wrong chair, and nobody dares to say. The whole summit takes place around a misunderstanding.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
        },
        {
            "label": "Serve the good biscuits",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_silent_crisps",
                            },
                        ],
                    },
                    "success": "You add a bowl of silent crisps. For an hour nobody can tell they're eating, or why they've stopped arguing.",
                    "failure": "An alien eats all the silent crisps without noticing, then the bowl. Mr Pemberton takes it personally.",
                },
            ],
            "description": "Nobody can stay angry with a chocolate digestive.",
            "critical_success": "The biscuits are so good that Znarf asks for the recipe and Mr Pemberton asks for a second one. Both sides leave with a packet and a promise.",
            "success": "The biscuits work. For twenty minutes, nobody mentions the hedge. It feels like progress.",
            "mild_success": "The biscuits work for a while. Then someone takes the last one, and the mood changes.",
            "mild_failure": "The biscuits are the cheap ones. A councillor says so, and so does an alien, in a different language.",
            "failure": "An alien eats all the biscuits, including the plate. Mr Pemberton takes it personally.",
            "critical_failure": "The biscuits are a gift from Znarf, and Mr Pemberton thinks they're poisoned. The summit is cut short, and the biscuits are 'tested'.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
        },
        {
            "label": "Make them share the settee",
            "description": "Close contact creates understanding. It also creates sofa-sharing.",
            "critical_success": "Mr Pemberton and Znarf end up sharing a blanket and a very awkward silence. By the end, they've both agreed that the other has nice hands.",
            "success": "They share the settee, with a cushion between them. It's a cushion of peace.",
            "mild_success": "They share the settee, though both of them sit very far to the edge. The sofa tips.",
            "mild_failure": "Mr Pemberton stands up. Znarf stands up. They stand there, being polite, for twenty minutes.",
            "failure": "Znarf sits on Mr Pemberton's hat. There is a hush, then a silence, then a bigger silence.",
            "critical_failure": "Both of them sit on the same cushion, which isn't a cushion. It's a neighbour's cat.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"stress": 15, "happiness": "-S"},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
        },
        {
            "label": "Lock the doors until they agree",
            "description": "It's an old trick. It might work. It's also, technically, a hostage situation.",
            "difficulty": "hard",
            "critical_success": "After five hours, three plates of sandwiches and one song, they agree to everything. They hug. You're freed, a hero.",
            "success": "After a long afternoon, they reach a deal about the swan and the landing leg. They shake hands and leave through the back.",
            "mild_success": "They reach a half-deal, on the strength of a cheese sandwich. You'll take it.",
            "mild_failure": "They agree on nothing, but they do agree you're being annoying. It's a start.",
            "failure": "They agree, in unison, that you're a tyrant. The door is opened by the fire brigade.",
            "critical_failure": "They agree to cooperate, but only to escape through your bay window. It's a big window, and a bigger bill.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": 20, "money": "-S"},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
            "money_lost": {"critical_failure": -180},
        },
    ],
}
