# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   home_pigeon_strike [home_life/pigeon_strike.py]: join_the_union on a win (in 4 to 9 days)
# --- End of story links ---

# The Loft Pigeons' Union

EVENT = {
    "id": "home_pigeon_union",
    "title": "The Loft Pigeons' Union",
    "description": (
        "The pigeons in your loft have started a union. There's a little protest by the hatch. One of them is holding a tiny sign that says 'FAIR CRUMBS FOR ALL'.\n\nTheir leader, a large grey bird called Derek, has asked for a meeting. He has brought a clipboard."
    ),
    "options": [
        {
            "label": "Negotiate in good faith",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_flat_of_your_own",
                                "option": "make_peace_with_derek",
                                "outcome": "win",
                            }
                        ]
                    },
                    "mild_success": "Another Derek. You've handled a Derek before, though that one was a lizard. You get half a deal.",
                    "success": "Another Derek. You know how Dereks work: you offer a little hat. The strike is off.",
                    "critical_success": "The pigeon Derek has heard good things from the lizard Derek. You agree at once.",
                    "failure": "You try what worked on Derek the lizard. This Derek finds the comparison offensive and calls a general strike.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_cat_translator",
                                "option": "switch_it_off_and_pretend_it_never_happened",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You try the cat collar on Derek. Fair terms, clearly put, crumbs on Fridays. Why has nobody done this before?",
                    "failure": "You try the cat collar on Derek. It translates everything into Cat. He calls a general strike.",
                    "critical_failure": "The collar translates your offer as 'I am going to eat you'. Derek gets much angrier.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "money_get_rich_scheme",
                                "option": "train_pigeons_as_couriers",
                            }
                        ]
                    },
                    "mild_success": "These are your old courier pigeons. They haven't forgotten the hours. You get half a deal.",
                    "failure": "These are your old courier pigeons, and they haven't forgiven the workload. General strike.",
                },
            ],
            "description": "Sit down with Derek. Listen to him.",
            "critical_success": "You and Derek make a famous deal. The pigeons guard the house from burglars and leave your washing alone forever.",
            "success": "You agree on crumbs on Fridays. The pigeons are happy and promise to stop cooing at 4 a.m.",
            "mild_success": "Derek accepts your offer, but wants it in writing. In crumbs.",
            "mild_failure": "Derek walks out of the talks. The pigeons stage a sit-in on your bed.",
            "failure": "Derek calls a general strike. Every pigeon in the street now lives on your windowsill.",
            "critical_failure": "The pigeons go on hunger strike, and it's somehow your fault in the local paper.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+M"},
            "failure_effects": {"stress": 20, "money": "-XS"},
        },
        {
            "label": "Hire seagulls to replace them",
            "key": "hire_scab_seagulls",
            "description": "Bring in some tough birds from outside.",
            "critical_success": "The seagulls are so terrifying that the pigeons drop their demands. Then the seagulls leave. You win.",
            "success": "The seagulls scare the pigeons into accepting a small deal. Peace, with some screeching.",
            "mild_success": "The seagulls do their job, then steal your chips and leave.",
            "mild_failure": "The seagulls join the union. Now you have two problems.",
            "failure": "The seagulls take over the loft and demand more than the pigeons ever did.",
            "critical_failure": "The seagulls and pigeons merge into one big union. They have a logo. They send you a list of demands each morning.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"stress": 25},
        },
        {
            "label": "Join the union",
            "description": "If you can't beat them...",
            "critical_success": "The pigeons make you an honorary member. You get a tiny badge, a free bread roll every morning and a vote.",
            "success": "The pigeons welcome you. You coo at meetings. Derek calls you comrade.",
            "mild_success": "You're allowed to join, but only as a junior member. You do the tea.",
            "mild_failure": "The union makes you go on strike too. You can't go to work. Your boss is confused.",
            "failure": "You're expelled from the union for 'being a big pink thing'. Derek is sorry, but rules are rules.",
            "critical_failure": "You're elected union leader, then blamed for everything. The pigeons vote against you while sitting on your head.",
            "performance_lost": {"mild_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "mild_failure": "The union makes you go on strike too. You can't leave the house. The milkman is confused.",
                }
            ],
            "checks": {"happiness": 1, "social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Seal the loft",
            "description": "No pigeons, no problem.",
            "critical_success": "You seal the loft perfectly. The pigeons move next door, where Derek runs for local council. He wins.",
            "success": "The loft is sealed. The pigeons leave a polite note and go.",
            "mild_success": "Most of the pigeons leave. Derek stays. He's earned it.",
            "mild_failure": "You seal the loft with yourself inside it. Derek lets you out, eventually.",
            "failure": "The pigeons get in through the chimney. They're furious now, and very sooty.",
            "critical_failure": "You fall through the loft floor, then the bathroom floor, then the kitchen floor. The pigeons applaud from above and take over the house.",
            "deadly": "Fell through the loft floor while locking out the pigeons",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"money": "-S", "stress": "-M"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Call on your old comrades in the loft",
            "description": "You still have your card.",
            "critical_failure": "They check the card, find it's a bus pass, and tar you with what they have.",
            "failure": "The comrades vote that this is a private matter and go for chips.",
            "mild_failure": "They send one pigeon, who sits there.",
            "mild_success": "The pigeons vote by raising their wings. Their leader agrees to Fridays.",
            "success": "You're one of them. The argument is ended at once, and you win.",
            "critical_success": "You're elected leader by a huge number of votes, with a wage paid in crumbs and a tiny armband.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "happened": [
                    {
                        "event": "home_pigeon_strike",
                        "option": "march_with_the_pigeons",
                        "outcome": "win",
                    },
                ],
            },
        },
    ],
}
