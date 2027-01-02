# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_goose_lodger_party [goose_lodger/after_goose_lodger_party.py]: go_out_until_it_s_over on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The goose lodger has friends round.

EVENT = {
    "id": "goose_lodger_party",
    "title": "Forty Geese in the Living Room",
    "weight": 4,
    "conditions": {"flags": ["goose_lodger"]},
    "description": "You open your front door to loud honking. Your lodger is having a few friends over. Forty of them. One is standing on the table, and the food cupboard is empty.",
    "options": [
        {
            "label": "Throw them all out",
            "description": "This is not that kind of house.",
            "critical_success": "You clear the house with a broom and great authority. The goose is so ashamed that it goes too.",
            "success": "Out they go, in single file. The lodger stays, and tidies, a bit.",
            "mild_success": "Most of them leave. Three are still in the airing cupboard.",
            "mild_failure": "They vote on whether to leave. You lose.",
            "failure": "You're put out of your own house until the party ends.",
            "critical_failure": "Forty geese take it personally. They go over you like a tide, and the party carries on round what's left. Somebody puts a drink down on you.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "critical_success_sets": {"flags": ["-goose_lodger"]},
            "failure_effects": {"health": -20, "money": "-S"},
            "deadly": "Tried to throw forty geese out of a party",
        },
        {
            "label": "Join the party",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_pigeon_union",
                                "option": "join_the_union",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You mention your union card. Forty geese respect workers' unions and teach you the good dance.",
                    "failure": "One of them hears you march with pigeons. The game where you're the bread starts at once.",
                },
                {
                    "conditions": {"happened": [{"event": "war_battle"}]},
                    "success": "The geese have heard about Cherry Close. Because you were there, they let you lead the goose dance.",
                },
            ],
            "description": "If you can't beat them.",
            "critical_success": "You're the life of the party. The geese collect money to pay for the food, and more.",
            "success": "You learn a goose dance and make forty friends of a sort.",
            "mild_success": "You have fun, mostly in the corner with a quiet male goose.",
            "mild_failure": "The music is all honking. You get a headache.",
            "failure": "They play a game where you're the bread.",
            "critical_failure": "You wake up with no eyebrows and a bill for the whole thing.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Go out until it's over",
            "description": "You were never here.",
            "critical_success": "You have a wonderful evening out and come home to a spotless house and an apology.",
            "success": "A nice long walk. They're gone by the time you're back.",
            "mild_success": "You sit on a bench until the honking stops.",
            "mild_failure": "It rains. The party doesn't stop.",
            "failure": "They're still there in the morning, and someone is in your bed.",
            "critical_failure": "You come home to find the lodger has rented your bedroom to someone else.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
    ],
}
