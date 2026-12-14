# Running for the Council, part two (after election_the_nomination): the
# campaign launch. A slogan (election_slogan) or an endorsement
# (election_endorsed) helps later; leads to election_leaflet_war.

EVENT = {
    "id": "election_campaign_launch",
    "title": "The Campaign Launch",
    "description": (
        "Your campaign launches today in the village hall, in front of eleven people, "
        "a tea urn and a reporter from the local paper who is mainly here for the "
        "biscuits.\n\n"
        "Councillor Bramble's campaign launched this morning. It was the goat standing "
        "in a field. The polls have it at 94%."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Unveil a catchy slogan",
            "description": "Short. Punchy. Rhymes, ideally.",
            "critical_success": "'FEWER GOATS, MORE BOATS.' Nobody knows what it means. Everybody chants it. It's on a mug by teatime.",
            "success": "'A Human for the Humans.' Simple, true and printed on two hundred badges. The hall claps.",
            "mild_success": "'Vote for Me, I'm Not a Goat.' It's not poetry, but people remember it.",
            "mild_failure": "Your slogan is so long it needs two banners and an interval. Nobody remembers the end.",
            "failure": "The banner is printed with a typo: 'VOTE FOR ME, I'M NOT A GOAT?' It raises questions.",
            "critical_failure": "You unveil the banner and the goat is standing behind it, eating it. The photo is on every front page.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["election_slogan"]},
            "followup": {"event": "election_leaflet_war", "in_days": 1},
            "failure_followup": {"event": "election_leaflet_war", "in_days": 1},
        },
        {
            "label": "Win over the knitting circle",
            "description": "The most feared voting bloc in town.",
            "critical_success": "The knitting circle endorses you, knits you a campaign jumper and threatens anyone who disagrees. You are unstoppable.",
            "success": "After two hours of scones and a pattern you didn't follow, the knitting circle endorses you. That's forty votes.",
            "mild_success": "The knitting circle endorses you, a bit grudgingly. One of them still has a goat tea cosy.",
            "mild_failure": "You drop a stitch. The room goes silent. The knitting circle stays neutral, coldly.",
            "failure": "You call it 'a bit of a hobby'. The knitting circle turns its back on you as one.",
            "critical_failure": "You sit on Mrs Pemberton's needles. The knitting circle knits the goat a sash that says 'NOT THEM'.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["election_endorsed"]},
            "followup": {"event": "election_leaflet_war", "in_days": 1},
            "failure_followup": {"event": "election_leaflet_war", "in_days": 1},
        },
        {
            "label": "Ask your mentor to back you",
            "description": "A word from someone wise goes a long way.",
            "conditions": {"cast": {"mentor": "met"}},
            "critical_success": "Your mentor gives a speech so moving the reporter forgets the biscuits. You have a powerful endorsement.",
            "success": "Your mentor stands up, says 'This one's all right', and sits down. It's enough. You're endorsed.",
            "mild_success": "Your mentor backs you, though they keep calling you by the wrong name. Still counts.",
            "mild_failure": "Your mentor says they 'don't get involved in politics', then asks if they can stroke the goat.",
            "failure": "Your mentor says no, kindly but firmly, and makes you a cup of tea about it.",
            "critical_failure": "Your mentor turns out to have been the goat's campaign manager since 1985. Awkward.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["election_endorsed"], "cast": {"mentor": "+1"}},
            "followup": {"event": "election_leaflet_war", "in_days": 1},
            "failure_followup": {"event": "election_leaflet_war", "in_days": 1},
        },
        {
            "label": "Withdraw quietly",
            "description": "It was a lovely idea. Was.",
            "critical_success": "You withdraw with such dignity that the goat sends you a card. It's mostly eaten, but the thought is there.",
            "success": "You take your name off the ballot. The clerk understands. The goat doesn't look up.",
            "mild_success": "You withdraw. A bit of you is relieved. A bit of you will always wonder.",
            "mild_failure": "You withdraw, but the ballot papers are already printed. Your name stays on, with a sad little line through it.",
            "failure": "You withdraw, and the paper runs it as 'CANDIDATE FLEES GOAT'.",
            "critical_failure": "You withdraw, and the goat's campaign van does a lap of honour round your house. Twice.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["-election_candidate"]},
            "failure_sets": {"flags": ["-election_candidate"]},
        },
    ],
}
