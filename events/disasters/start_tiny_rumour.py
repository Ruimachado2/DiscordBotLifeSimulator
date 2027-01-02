# Can start a spreading rumour (data/disasters.py).

EVENT = {
    "id": "disaster_start_tiny_rumour",
    "title": "A Tiny Rumour",
    "description": (
        "At the bus stop you overhear two people talking. One says, quite clearly, "
        "'...and apparently {name} keeps a goat in the attic.' You do not keep a goat "
        "in the attic. You have never kept a goat anywhere.\n\n"
        "The other person says 'I KNEW it.'"
    ),
    "options": [
        {
            "label": "Set the record straight right now",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "reporter": "met",
                        },
                    },
                    "success": "They believe you, mostly because {reporter} the reporter already says you're royalty, and royal people don't keep goats.",
                    "failure": "{reporter} the reporter pops out of the shelter. 'A ROYAL goat?' Now everyone knows.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "neighbour_roof_llama",
                            },
                        ],
                    },
                    "success": "You explain it was a llama, once, on the roof, and not yours. They accept this.",
                    "failure": "You say 'it was a llama, not a goat'. Now it's a goat AND a llama.",
                },
            ],
            "description": "'Excuse me. I am {name}. There is no goat.'",
            "critical_success": "You're so calm and charming that they apologise and spread a nice rumour about you instead.",
            "success": "They're embarrassed and promise to tell everyone it isn't true. The rumour is over.",
            "mild_success": "They believe you, mostly. The rumour fades.",
            "mild_failure": "'That's exactly what someone with a goat would say.' The rumour spreads.",
            "failure": "You get flustered and say 'it's only a small goat'. Now everyone knows.",
            "critical_failure": "You deny it so loudly the whole bus stop hears. By lunchtime the goat has a name.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": 15},
            "failure_sets": {"flags": ["disaster_rumour"]},
        },
        {
            "label": "Start a bigger, sillier rumour about someone else",
            "description": "Beat a rumour with a bigger one.",
            "critical_success": "Your rumour about Mayor {mayor} and the hot-air balloon is so good that everyone forgets about the goat. Genius.",
            "success": "Your counter-rumour works. Nobody's talking about goats any more, but the neighbours haven't forgotten who started it.",
            "mild_success": "It half works. People now think there's a goat AND a hot-air balloon, but neither are yours.",
            "mild_failure": "People find out you started it, and think you started the goat one too. It spreads.",
            "failure": "Now there are two rumours, and both are about you.",
            "critical_failure": "The rumours merge. You now have a goat that flies a hot-air balloon. It's everywhere.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-M"},
            "failure_sets": {"flags": ["disaster_rumour"]},
            "sets": {"rep": {"neighbours": "-1"}},
        },
        {
            "label": "Just ignore it",
            "key": "rise_above_it",
            "description": "People will talk. Let them.",
            "critical_success": "You stay so calm and dignified that people start a rumour about how dignified you are.",
            "success": "You ignore it. It dies out in a few days. Nobody even remembers it.",
            "mild_success": "A few people ask about the goat. You smile mysteriously. After a while they stop.",
            "mild_failure": "Your silence is taken as a confession. The rumour grows.",
            "failure": "By Friday, people are leaving hay on your doorstep.",
            "critical_failure": "The local paper rings to ask for a photo of the goat.",
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "failure_sets": {"flags": ["disaster_rumour"]},
        },
    ],
}
