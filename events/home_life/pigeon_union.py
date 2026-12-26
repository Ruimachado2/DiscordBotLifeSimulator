# The Loft Pigeons' Union

EVENT = {
    "id": "home_pigeon_union",
    "title": "The Loft Pigeons' Union",
    "description": (
        "The pigeons in your loft have unionised. There's a little picket "
        "line by the hatch. One of them is holding a tiny placard that says "
        "'FAIR CRUMBS FOR ALL'.\n\n"
        "Their shop steward, a large grey bird called Derek, has asked for "
        "a meeting. He has brought a clipboard."
    ),
    "options": [
        {
            "label": "Negotiate in good faith",
            "description": "Sit down with Derek. Hear him out.",
            "critical_success": "You and Derek strike a historic deal. The pigeons guard the house from burglars and leave your washing alone forever.",
            "success": "You agree on crumbs on Fridays. The pigeons are happy and promise to stop cooing at 4 a.m.",
            "mild_success": "Derek accepts your offer, but wants it in writing. In crumbs.",
            "mild_failure": "Derek walks out of the talks. The pigeons stage a sit-in on your bed.",
            "failure": "Derek calls a general strike. Every pigeon in the street now lives on your windowsill.",
            "critical_failure": "The pigeons go on hunger strike, and it's somehow your fault in the local paper.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "money": "-XS"},
        },
        {
            "label": "Hire scab seagulls",
            "description": "Bring in some outside muscle.",
            "critical_success": "The seagulls are so terrifying that the pigeons drop their demands. Then the seagulls leave. You win.",
            "success": "The seagulls scare the pigeons into accepting a small deal. Peace, with some screeching.",
            "mild_success": "The seagulls do their job, then steal your chips and leave.",
            "mild_failure": "The seagulls join the union. Now you have two problems.",
            "failure": "The seagulls take over the loft and demand more than the pigeons ever did.",
            "critical_failure": "The seagulls and pigeons merge into one big union. They have a logo. They send you a list of demands each morning.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"stress": "+L"},
        },
        {
            "label": "Join the union",
            "description": "If you can't beat them...",
            "critical_success": "The pigeons make you an honorary member. You get a tiny badge, a free bread roll every morning and a vote.",
            "success": "The pigeons welcome you. You coo at meetings. Derek calls you comrade.",
            "mild_success": "You're allowed to join, but only as a junior member. You do the tea.",
            "mild_failure": "The union makes you go on strike too. You can't go to work. Your boss is confused.",
            "failure": "You're expelled from the union for 'being a big pink thing'. Derek is sorry, but rules are rules.",
            "critical_failure": "You're elected union leader, then blamed for everything. The pigeons hold a vote of no confidence on your head.",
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
            "critical_failure": "You fall through the loft floor into the bathroom. The pigeons applaud from above.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"money": "-S", "stress": "-M"},
            "failure_effects": {"health": "-M"},
        },
    ],
}
