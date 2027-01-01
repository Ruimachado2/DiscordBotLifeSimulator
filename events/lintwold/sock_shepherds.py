# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   lintwold_socks_come_back [lintwold/sock_flock_returns.py]: set_the_whole_flock_free on a win (in 1 to 2 days)
# --- End of story links ---

EVENT = {
    "id": "lintwold_sock_shepherds",
    "title": "The Sock Shepherds",
    "place": "lintwold",
    "description": (
        "Across the grey hills, a great flock is grazing: thousands of odd "
        "socks, each missing its pair, hopping gently through the lint. "
        "An old shepherd in a bobble hat leans on a crook made from a coat "
        "hanger. 'Lost ones,' he says. 'They all end up here.'"
    ),
    "options": [
        {
            "label": "Help him herd the socks",
            "conduct": "kind",
            "description": "It's honest work, and the socks look lonely.",
            "critical_success": "You herd the whole flock home before the lint storm. The shepherd gives you his bobble hat, which never lets your ears get cold.",
            "success": "You spend a peaceful day herding socks. They follow you like ducklings by the end of it.",
            "mild_success": "The socks mostly go where you want. One stripy one keeps escaping. You grow fond of it.",
            "mild_failure": "The socks stampede. You're trampled by a hundred soft feet, which is less bad than it sounds, but still bad.",
            "failure": "You lose half the flock in a lint drift. The shepherd doesn't say anything. He doesn't have to.",
            "critical_failure": "A herd of wild football socks charges you. You go under, studs and all, and the smell finishes the job. The shepherd takes off his hat, then thinks better of holding it near his nose.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_effects": {"health": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["escaped_lintwold"],
                        "happened": [{"event": "lintwold_sock_shepherds"}],
                    },
                    "success": "The shepherd looks up. 'You again.' He hands you the spare hanger, and the socks fall in behind you as if you never left.",
                    "mild_success": "The socks remember you, mostly the one that thought you'd abandoned it.",
                    "failure": "The flock hasn't forgiven you for going home. Half of them walk into a lint drift on purpose.",
                }
            ],
            "deadly": "Trampled by wild football socks",
        },
        {
            "label": "Look for your own lost socks",
            "description": "That blue one from 2019 has to be here somewhere.",
            "critical_success": "You find every sock you've ever lost, including the lucky one from school. They hop over to you joyfully. You weep a little.",
            "success": "You find your favourite blue sock! It recognises you and nuzzles your ankle. A reunion years in the making.",
            "mild_success": "You find one of yours. It's the ugly Christmas one. Still, it's nice to see a familiar face.",
            "mild_failure": "You search all day and only find socks belonging to other people. One belongs to your neighbour. Interesting.",
            "failure": "You trip over a sock, then a hill of socks, then fall into a sock valley. You don't find yours.",
            "critical_failure": "Your lost socks have formed a gang. They hold a grudge for all those years in the dryer. They chase you off.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "spider_web_laundry",
                                "option": "take_it_all_to_the_launderette",
                                "outcome": "failure",
                            }
                        ]
                    },
                    "success": "There they are: every sock the launderette swore it never had. They nuzzle your ankles, all at once.",
                    "failure": "The socks the launderette lost see you coming and lead you into a sock valley on purpose.",
                }
            ],
        },
        {
            "label": "Set the whole flock free",
            "description": "Socks deserve to roam.",
            "critical_success": "You open the gate and the socks spill over the hills, singing a wordless sock song. The shepherd smiles for the first time in decades.",
            "success": "The socks bound off into the lint, free. The shepherd shrugs: 'They'll come back. Lost things always do.'",
            "mild_success": "Most of the socks wander off. A few stay with the shepherd, who seems relieved.",
            "mild_failure": "The socks refuse to leave. They like the shepherd. You feel a bit silly.",
            "failure": "The shepherd is furious. He whacks you with his coat hanger and spends all night rounding them up.",
            "critical_failure": "The freed socks run straight into the Moth Duchess's garden. She eats several, then sends guards for you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "critical_failure_effects": {"health": "-XS"},
        },
    ],
}
