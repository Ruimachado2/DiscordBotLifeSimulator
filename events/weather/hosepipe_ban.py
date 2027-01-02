# Day Nine Without a Hosepipe

EVENT = {
    "id": "wx_hosepipe_ban",
    "faction": "council",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Day Nine Without a Hosepipe",
    "description": "Day nine of the hosepipe ban, which the council brings in when it feels like it, not when it's hot. {neighbour} has been seen at the fence at midnight, looking at a very green lawn that is not theirs, and then at yours.\n\nThe council has put up posters.",
    "conditions": {
        "cast": {
            "neighbour": "met",
        },
    },
    "options": [
        {
            "label": "Water secretly by moonlight",
            "description": "With a teapot.",
            "critical_success": "Yours becomes the only green lawn in the county and nobody can prove a thing. Tourists come.",
            "success": "A healthy lawn and a clean record.",
            "mild_success": "A patchy lawn, and a sore back.",
            "mild_failure": "{neighbour} coughs loudly from the hedge every time you pour.",
            "failure": "A council officer pops up from behind the rain barrel and writes out a fine.",
            "critical_failure": "You're caught, photographed and made the face of the next poster.",
            "checks": {
                "stress": -1,
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": 20,
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-M",
            },
            "failure_sets": {
                "rep": {
                    "council": "-1",
                },
            },
        },
        {
            "label": "Report the green lawns",
            "description": "It's your duty.",
            "critical_success": "The council is so grateful that it sends a letter of praise and takes something off your council bill.",
            "success": "Your report is logged, stamped and admired.",
            "mild_success": "Your report is logged under 'gossip'.",
            "mild_failure": "They send round someone to inspect your lawn first.",
            "failure": "{neighbour} finds your name on the form.",
            "critical_failure": "You report a lawn that turns out to be carpet. The whole street is talking about you.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "sets": {
                "rep": {
                    "council": "+1",
                    "neighbours": "-1",
                },
            },
            "failure_sets": {
                "cast": {
                    "neighbour": "-1",
                },
            },
        },
        {
            "label": "Share your washing-up water",
            "conduct": "kind",
            "description": "All in it together.",
            "critical_success": "{neighbour} is moved to tears and the whole street passes buckets along in your honour.",
            "success": "{neighbour} thanks you warmly and brings round a jug of squash.",
            "mild_success": "{neighbour} takes it, sniffs it and says it'll do.",
            "mild_failure": "It's mostly gravy. The flies arrive.",
            "failure": "You trip and empty the bowl over {neighbour}'s sandals.",
            "critical_failure": "Something in your washing-up water kills the prize begonia.",
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "social": "-S",
            },
            "sets": {
                "cast": {
                    "neighbour": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "neighbour": "-1",
                },
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "standing": {"critical_success": {"neighbours": "+2"}},
        },
        {
            "label": "Ask your cloud to do the watering",
            "description": "No hose, no law broken.",
            "critical_success": "Your cloud waters every lawn in the street in turn. They're talking about a statue of you both.",
            "success": "A gentle, exactly lawn-shaped shower. The council can find nothing to object to.",
            "mild_success": "It waters the path very thoroughly.",
            "mild_failure": "It won't work to order and drips on your head instead.",
            "failure": "It waters {neighbour}'s lawn and not yours, with obvious affection.",
            "critical_failure": "It brings friends. The street floods, and the posters now show you.",
            "conditions": {
                "happened": [{"event": "wx_own_cloud", "option": "befriend", "outcome": "win"}]
            },
            "effects": {"happiness": "+L"},
            "sets": {"cast": {"neighbour": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Fetch water from the frogs' ditch",
            "description": "You did get it for them.",
            "critical_success": "The frogs form a bucket chain and do the whole lawn. It is the "
            "talk of the county, and nothing in it is illegal.",
            "success": "A polite word, two cans and a green lawn, all within the rules.",
            "mild_success": "You get one can and a passenger.",
            "mild_failure": "The frogs want to discuss it first, at length.",
            "failure": "People think you're using the ditch too much.",
            "critical_failure": "You empty the half ditch. There is a protest on your lawn.",
            "conditions": {
                "happened": [
                    {"event": "wx_frog_petition", "option": "speak_for_them", "outcome": "big_win"}
                ]
            },
            "effects": {"happiness": "+M", "fitness": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"frogs": "-1"}},
        },
        {
            "label": "Claim the lawn as the Pond's embassy",
            "key": "member_diplomatic_water",
            "description": "Local rules don't cover embassies.",
            "conditions": {"flags": ["member_frogs"]},
            "critical_success": "The council looks it up, finds you're right and sends a welcome hamper. Your lawn has never been greener.",
            "success": "The frogs move onto the lawn, you water your guests and nobody can say a word.",
            "mild_success": "It holds, provided there's a frog on the lawn at all times.",
            "mild_failure": "The council wants three copies of the form, and the grass turns yellow while you write.",
            "failure": "The council doesn't recognise the Pond this week. There's a fine.",
            "critical_failure": "You're found with a hose, a sash and no frogs. It makes the next poster.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": 15},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
    ],
}
