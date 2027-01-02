# The Unsupervised Bouncy Castle

EVENT = {
    "id": "fete_bouncy_castle",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Unsupervised Bouncy Castle",
    "description": "The bouncy castle man has gone for chips. The castle stands empty, wheezing gently, with a sign that says 'under twelves only'.",
    "options": [
        {
            "label": "Have a go anyway",
            "description": "You still feel twelve inside.",
            "critical_success": "You do a double somersault to gasps from the whole field. You've never felt so alive.",
            "success": "Pure joy. Your shoes are somewhere, and you don't care.",
            "mild_success": "A lovely bounce, cut short by a stern six-year-old.",
            "mild_failure": "You bounce once, badly, and land on your bottom.",
            "failure": "You bounce clean off the side and into the hay bales.",
            "critical_failure": "You take one mighty bounce just as a large man lands on the other end. You go up, over the tea tent, over the church and out of sight. Nobody had planned a landing.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": "-M"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-M"},
            "critical_success_effects": {"stress": -15},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_trampoline",
                                "option": "go_for_the_top_bounce",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After the neighbours' trampoline this is gentle stuff, and you bounce like a professional. Your shoes are somewhere.",
                    "failure": "The trampoline gave you big ideas. The castle has walls, briefly, and then you're in the hay bales.",
                }
            ],
            "deadly": "Bounced clean over the church",
        },
        {
            "label": "Guard it until he's back",
            "description": "Somebody responsible has to.",
            "critical_success": "He returns to find a perfect orderly queue, and gives you chips and a day's takings.",
            "success": "You keep the peace. He thanks you with a warm chip.",
            "mild_success": "You keep most of them off. One small one is still missing.",
            "mild_failure": "The children overrun your position.",
            "failure": "You're taken for the owner and have to deal with a complaint about a grazed knee.",
            "critical_failure": "The pump stops while you're leaning on it, with eight children aboard.",
            "effects": {"social": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Sit on the edge and reflect",
            "description": "A wobbly bench for a wobbly time.",
            "critical_success": "Gently rocking, you solve a problem that's bothered you for a year.",
            "success": "A very soothing sit.",
            "mild_success": "Nice, until someone jumps and launches you a foot in the air.",
            "mild_failure": "You fall asleep and wake with a small child drawing on your arm.",
            "failure": "You can't get up again, and have to roll off in front of the brass band.",
            "critical_failure": "Your belt buckle bursts a hole in the castle. It lets out a long sigh, as if it blames you.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "difficulty": "easy",
            "money_lost": {"critical_failure": -100},
            "critical_failure_effects": {"happiness": -20},
        },
    ],
}
