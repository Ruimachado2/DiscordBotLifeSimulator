# The National Queueing Championship

EVENT = {
    "id": "sport_queueing_championship",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The National Queueing Championship",
    "description": (
        "The National Queueing Championship is in town. Competitors stand "
        "in a line for nine hours while judges in blazers score posture, "
        "patience and the quality of their tutting.\n\n"
        "Last year's champion has not moved since. Nobody is sure he knows it's over."
    ),
    "options": [
        {
            "label": "Enter the main queue",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "job_queue_holder"}]},
                    "success": "You've done nine hours on a folding stool for a woman in a good coat. You take silver without even using a stool.",
                    "mild_success": "Your professional queueing shows, though a judge says it looks a bit paid-for.",
                    "failure": "Out of professional habit, you try to sell your place. The judges have never seen anything like it.",
                }
            ],
            "description": "Nine hours. No snacks. No eye contact.",
            "critical_success": "You queue so perfectly that the queue behind you forms a second, smaller queue just to watch. Gold medal, standing ovation and a joy so pure you stand in line to collect it.",
            "success": "You stand still for nine hours with flawless dignity. The judges award you silver and a commemorative ticket stub.",
            "mild_success": "You do quite well, though you moved your feet twice and a judge wrote 'fidgety' in your file for ever.",
            "mild_failure": "You sigh audibly in hour six. The whole queue turns round. You are not disqualified, but you are judged.",
            "failure": "You ask someone if this is the queue. It is the queue. Everyone knows it is the queue. You are asked to leave.",
            "critical_failure": "You accidentally push in. The crowd gasps. Three pensioners faint. Your name is read aloud at the closing ceremony as a warning to others.",
            "checks": {"stress": -1, "health": 1},
            "critical_success_effects": {"happiness": 40},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "critical_failure_effects": {"social": -40},
        },
        {
            "label": "Enter freestyle tutting",
            "description": "The judges want artistry.",
            "critical_success": "Your tut is so crisp and disapproving that a passing bus stops out of shame. The trophy is yours, and you tut at it lovingly.",
            "success": "Your tutting routine moves the judges to quiet, dignified tears. First place in Freestyle.",
            "mild_success": "Your tut is good but copied from others. Third place. A judge says you have 'a tut with potential'.",
            "mild_failure": "You tut too early and the crowd turns against you. A rival tuts at your tutting. It's terrible.",
            "failure": "Your tut comes out as a sneeze. The judges talk for twenty minutes and then all tut at you together.",
            "critical_failure": "You tut so hard your jaw clicks out of place. You spend the evening in A&E, tutting silently through a bandage.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+M"},
            "sets": {"flags": ["mood_smug"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "celeb_newsreader_queue",
                                "option": "play_the_live_reporter",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You tut, then report on your own tut in the voice you used with Hilary Voss. First place in Freestyle.",
                    "failure": "You start doing a live news report halfway through. The judges talk it over and then all tut at you together.",
                },
            ],
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Sell tea down the line",
            "description": "Thirsty people who can't leave. Hot drinks. Fortune.",
            "critical_success": "You sell 600 cups of tea and a man buys your flask for sentimental reasons. The organisers make you Official Tea Person.",
            "success": "A long line of thirsty, patient people. You sell out twice and go home fairly rich.",
            "mild_success": "Good sales, though half the queue refuse to leave their places to pay and you have to walk the whole line.",
            "mild_failure": "Competitors aren't allowed drinks. The spectators are. There are four spectators.",
            "failure": "You trip over the queue and spill tea down twelve competitors. They do not move. They just stare.",
            "critical_failure": "Your urn boils over, sets off the sprinklers and soaks the entire championship. The queue holds. Your stall does not.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "happiness": "+S"},
        },
        {
            "label": "Watch from the café",
            "description": "Queueing is a spectator sport now.",
            "critical_success": "You catch someone cheating (a man was secretly sitting on a stick with a seat) and become a local hero.",
            "success": "A peaceful day of commentary with strangers. Someone lends you binoculars and a biscuit.",
            "mild_success": "Calm enough, though nothing happened for six hours. That's the point, apparently.",
            "mild_failure": "You fall asleep and miss the only movement of the day: a cough in hour four.",
            "failure": "You accidentally join the queue on your way to the toilet and are made to stand for seven hours.",
            "critical_failure": "You cheer at the wrong moment and are banned from queueing for a month, which also means the post office.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
    ],
}
