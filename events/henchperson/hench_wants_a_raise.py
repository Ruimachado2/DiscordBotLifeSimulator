# The henchperson (engine/henchperson.py) wants more money.

EVENT = {
    "id": "hench_wants_a_raise",
    "title": "{hench} Wants to Talk to You",
    "description": (
        "{hench} knocks on your door holding a laminated sheet titled 'MY CONTRIBUTIONS'. "
        "It lists every time they've taken the blame for you, with dates, diagrams and "
        "a small drawing of a sad face.\n\n"
        "'I'd like a raise,' says {hench}. 'Or I'd like to talk to someone about my options.'"
    ),
    "conditions": {"flags": ["has_henchperson"]},
    "options": [
        {
            "label": "Give them the raise",
            "conduct": "kind",
            "description": "They've earned it. They have the bruises to show it.",
            "critical_success": "{hench} is so grateful they frame the payslip. They'd do anything for you now.",
            "success": "{hench} shakes your hand firmly and gets back to work, whistling. More loyal.",
            "mild_success": "{hench} takes the raise and nods. That'll do. More loyal.",
            "mild_failure": "{hench} takes the raise and says 'about time'. Still, more loyal, a bit.",
            "failure": "{hench} takes the raise and complains it isn't enough, but stays loyal for now.",
            "critical_failure": "{hench} takes the raise, then asks for a company car. Loyal, but demanding.",
            "checks": {"social": 1},
            "effects": {"money": "-M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["hench_loyalty_up"]},
            "failure_sets": {"flags": ["hench_loyalty_up"]},
        },
        {
            "label": "Give them a fancy job title instead",
            "conduct": "selfish",
            "description": "'Senior Vice-Henchperson.' Titles are free.",
            "critical_success": "{hench} gasps. 'Senior Vice-Henchperson?' They print it on a mug. They've never been more loyal.",
            "success": "{hench} is delighted with the new title and tells everyone. More loyal, at no cost.",
            "mild_success": "{hench} suspects it's a trick but likes the title too much to argue. A bit more loyal.",
            "mild_failure": "{hench} sees straight through it. 'A title doesn't pay the rent.' Less loyal.",
            "failure": "{hench} laughs at you for a full minute. Much less impressed. Less loyal.",
            "critical_failure": "{hench} tells the other henchpeople at the henchperson pub. Now they all laugh at you. Less loyal.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["hench_loyalty_up"]},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "elected_councillor",
                        ],
                    },
                    "success": "You make them Deputy to the Councillor. {hench} has cards printed that afternoon.",
                    "mild_success": "'Councillor's Aide' is accepted, as long as it comes with a lanyard.",
                    "failure": "{hench} points out that you beat a goat and could surely afford actual money.",
                },
            ],
        },
        {
            "label": "Refuse",
            "description": "'You knew the job was dangerous when you took it.'",
            "critical_success": "{hench} sighs, nods, and respects you for standing firm. Nothing changes.",
            "success": "{hench} grumbles and goes back to work. For now.",
            "mild_success": "{hench} accepts it, but starts taking longer lunch breaks.",
            "mild_failure": "{hench} starts muttering 'unfair' under their breath every time you walk past. Less loyal.",
            "failure": "{hench} puts a 'WORKERS UNITE' poster up in your hallway. Less loyal.",
            "critical_failure": "{hench} goes on strike. On your sofa. Much less loyal.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
        },
        {
            "label": "Let them go",
            "description": "It's not working out. Clear your desk, {hench}.",
            "critical_success": "{hench} takes it well, hugs you, and leaves you a lovely card. No more wages to pay.",
            "success": "{hench} packs a small box and leaves quietly. No more wages, no more safety net.",
            "mild_success": "{hench} leaves, taking a stapler that might be yours.",
            "mild_failure": "{hench} leaves, slamming every door in the house on the way out.",
            "failure": "{hench} leaves and immediately goes to work for your rival.",
            "critical_failure": "{hench} leaves, and takes the kettle, the toaster and the cat flap.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "money": "-S"},
            "sets": {"flags": ["-has_henchperson"]},
            "failure_sets": {"flags": ["-has_henchperson"]},
        },
    ],
}
