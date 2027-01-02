# The Kraken Flume

EVENT = {
    "id": "swim_big_slide",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Kraken Flume",
    "description": "The leisure centre has reopened its big slide, the Kraken. It goes outside the building twice and nobody can say for how long.",
    "options": [
        {
            "label": "Go down head first",
            "description": "The sign says not to.",
            "critical_success": "You come out at record speed, skim the whole splash pool and land on your feet. A small boy salutes.",
            "success": "You shoot out like a greased otter to real applause. Worth every telling-off.",
            "mild_success": "A fine run, apart from the last bend, which you take mostly on your nose.",
            "mild_failure": "You stall halfway and have to wriggle down on your elbows while a queue shouts up the tube.",
            "failure": "You go round one bend backwards and arrive with your trunks and your dignity somewhere else.",
            "critical_failure": "You leave the flume sideways, clear the pool entirely and meet the vending machine.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "health": -20,
            },
            "critical_failure_sets": {
                "flags": ["mood_humiliated"],
            },
            "deadly": "Took the Kraken head first. It was not finished with them.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "swim_diving_board", "option": "dive", "outcome": "big_loss"}
                        ]
                    },
                    "success": "After that belly flop off the high board you have nothing left to fear. You shoot out like a greased otter to real applause.",
                    "failure": "The café remembers your belly flop and has come to the window. You go round one bend backwards and arrive with your dignity somewhere else.",
                },
            ],
        },
        {
            "label": "Go down sensibly",
            "description": "Arms crossed, as the poster shows.",
            "critical_success": "Perfect form. The lifeguard asks if you'd mind being the new poster.",
            "success": "A lovely, whooshy ride. You go round four more times.",
            "mild_success": "Pleasant, though you slow to a crawl on the flat bit and have to scoot.",
            "mild_failure": "Water up the nose for the entire outdoor section.",
            "failure": "The person behind sets off early and you finish as a pair, not speaking.",
            "critical_failure": "You stick. The staff turn up the water and you're delivered like a parcel.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
            },
        },
        {
            "label": "Walk back down the stairs",
            "description": "Past the whole queue.",
            "critical_success": "Someone near the bottom was about to give up too, and thanks you for your courage.",
            "success": "You get down with your head high and buy a hot chocolate to celebrate being alive.",
            "mild_success": "You escape, though a toddler asks loudly what's wrong with you.",
            "mild_failure": "The stairs are wet and narrow and everyone has an opinion.",
            "failure": "You're sent back up by a lifeguard who says it's one way only, and down you go, screaming.",
            "critical_failure": "You slip on the stairs, which have no water in them and somehow are worse.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-XS",
            },
        },
    ],
}
