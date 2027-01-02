# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   mus_night_log [museum/night_log.py]: sit_up_all_night on a win (in 2 days)
#   mus_season_ticket [museum/season_ticket.py]: set_a_trap on high success (in 4 to 10 days)
# --- End of story links ---

# A Night with the Otter

EVENT = {
    "id": "mus_night_watch",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Night with the Otter",
    "description": "Something at the museum keeps setting off the alarm at 3am. The museum manager asks who would like to stay up all night with the stuffed otter and a hot drink.",
    "options": [
        {
            "label": "Sit up all night",
            "description": "You and the otter. Eyes open.",
            "critical_success": "Around three you and the otter come to an agreement. The alarm never goes off again.",
            "success": "You stay awake, note everything and log one squeak of unknown origin.",
            "mild_success": "You nod off once. The otter is facing the other way when you wake, but you write up the rest.",
            "mild_failure": "You sleep straight through and wake with a stiff neck and a biscuit on your chest.",
            "failure": "A car alarm sends you diving into the Bronze Age display.",
            "critical_failure": "You scream at your own reflection and set off every alarm in the building.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+S",
                "stress": "+S",
            },
            "text_variants": [
                {
                    "conditions": {"flags": ["manor_settled"]},
                    "success": "After Mallowmere, one stuffed otter holds no fears. You stay awake and log one squeak.",
                    "failure": "You've slept in a haunted manor, and it's still a car alarm that sends you into the Bronze Age.",
                }
            ],
        },
        {
            "label": "Set a trap",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_season_ticket",
                                "option": "renew_it_for_the_pigeon",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You catch the culprit: the very old pigeon, who holds up its new season ticket and looks hurt.",
                    "failure": "The curator arrives early with the pigeon, on its season ticket, and both walk into the whole trap.",
                },
            ],
            "description": "Flour on the floor. Classic.",
            "critical_success": "The flour shows a single neat set of paw prints going to the biscuit tin and back. The curator frames a photo.",
            "success": "You catch the culprit: a very old pigeon with a season ticket.",
            "mild_success": "You learn it's something small. It's also something that likes flour.",
            "mild_failure": "The only footprints are yours. Hundreds of them.",
            "failure": "The curator arrives early and walks into the whole trap.",
            "critical_failure": "The flour gets into the ventilation. The museum looks like Christmas and smells like a bakery.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Go home at ten",
            "description": "The otter can look after itself.",
            "critical_success": "Nothing happens all night, and you're credited with deterring it.",
            "success": "You sleep in your own bed and feel marvellous.",
            "mild_success": "You sleep well, after a short telling-off.",
            "mild_failure": "The alarm rings you at three anyway.",
            "failure": "The curator finds your flask abandoned and draws conclusions.",
            "critical_failure": "The otter is found on your doorstep in the morning. Nobody can explain it, including you.",
            "effects": {
                "health": "+S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Let the old pigeon do it",
            "key": "deputise_the_old_pigeon",
            "description": "It has a season ticket. It may as well help.",
            "critical_success": "The pigeon does the rounds so well that the alarm never dares again, and you sleep through to a standing ovation.",
            "success": "The pigeon keeps watch and you keep the armchair. A perfect arrangement.",
            "mild_success": "It watches the biscuits, chiefly.",
            "mild_failure": "It falls asleep first.",
            "failure": "It sets off the alarm to show you where it is.",
            "critical_failure": "It invites every pigeon it knows.",
            "conditions": {
                "happened": [
                    {
                        "event": "mus_season_ticket",
                        "option": "renew_it_for_the_pigeon",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
    ],
}
