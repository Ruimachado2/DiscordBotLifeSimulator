# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_giant_marrow [village_fete/giant_marrow.py]: pick_it_up_to_judge on a big win (in 1 to 4 days)
# --- End of story links ---

# Follows winning the marrow at the fete.

EVENT = {
    "id": "fete_marrow_at_home",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "fete_giant_marrow",
        "option": "pick_it_up_to_judge",
        "outcome": ["success", "critical_success"],
        "in_days": [1, 4],
    },
    "once": True,
    "title": "The Marrow Is Still Here",
    "description": "The prize marrow has been in your hallway for days. It has its own end of the rug now, and people have to go round it.",
    "options": [
        {
            "label": "Stuff it and feed the street",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "tech_derek_loaf",
                                "option": "offer_to_bake_it_with_him",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Derek brings a banana loaf for dessert, made with the good recipe. People go home full and say kind things about you both.",
                    "failure": "Derek has come to help, with dried fruit. The oven door won't shut on it, and neither will the kitchen door.",
                },
            ],
            "description": "It'll take every dish in the house.",
            "critical_success": "The whole street comes with forks. There are speeches, seconds and a marrow toast.",
            "success": "A big, filling dinner. People go home full and say kind things about you.",
            "mild_success": "It feeds a few brave souls. The rest of the marrow goes back in the hallway.",
            "mild_failure": "It's still raw in the middle. Everyone is very polite and very hungry.",
            "failure": "The oven door won't shut on it, and neither will the kitchen door.",
            "critical_failure": "It bursts in the oven. You'll be scraping marrow off the ceiling until spring.",
            "effects": {"social": "+M", "happiness": "+S"},
            "checks": {"social": 1},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Hollow it out and make something",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_marrow_subjects",
                                "option": "rule_by_post",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You used to be the Marrow Monarch, so you know marrows. You make a lovely lantern that stops people in the street.",
                    "failure": "The people you ruled must never hear of this. You scoop too far and it collapses like a wet sock.",
                },
            ],
            "description": "A hat, a boat, a very small shed.",
            "critical_success": "Your marrow boat crosses the duck pond to cheers, and the fête committee asks for a repeat.",
            "success": "You make a splendid marrow lantern that stops people in the street.",
            "mild_success": "It makes a passable hat for about an hour.",
            "mild_failure": "It makes a boat for about a minute.",
            "failure": "You scoop too far and it collapses like a wet sock.",
            "critical_failure": "You get your head stuck in it and have to walk to a neighbour's for help.",
            "effects": {"happiness": "+M"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Leave it on a doorstep in the night",
            "description": "Somebody else's problem.",
            "critical_success": "A thank-you card arrives. They've wanted a marrow that size since they were small.",
            "success": "Nobody sees you. The hallway is yours again.",
            "mild_success": "You get away with it, though the rug never quite recovers.",
            "mild_failure": "It's too heavy to get further than your own step.",
            "failure": "You're seen rolling it up a neighbour's path at midnight.",
            "critical_failure": "It rolls back down the hill and takes a gate off.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_sets": {"rep": {"neighbours": "-1"}},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Post it to the people you ruled",
            "key": "post_it_to_your_subjects",
            "description": "They'd know what to do with it.",
            "critical_success": "The city of the Marrow Monarch holds a feast day and sends you a gift of money in a thick envelope.",
            "success": "It's received with a brass band, they write. Your hallway is yours.",
            "mild_success": "They say it's nice, and they've seen bigger.",
            "mild_failure": "The postage is very expensive.",
            "failure": "It comes back marked 'not at this address'.",
            "critical_failure": "It bursts in the sorting office and the bill follows you home.",
            "conditions": {
                "happened": [
                    {
                        "event": "travel_accidental_parade",
                        "option": "wave_like_royalty",
                        "outcome": "big_win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"mild_failure": "-XS", "critical_failure": "-S"},
        },
    ],
}
