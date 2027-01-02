# The rival filmed the meltdown.

EVENT = {
    "id": "reaction_rival_filmed_meltdown",
    "reaction": "meltdown",
    "followup_only": True,
    "conditions": {"cast": {"rival": "met"}},
    "title": "{rival} Filmed It",
    "description": (
        "Of course they did. Somehow {rival} was there for your meltdown, phone held "
        "sideways, recording.\n\n"
        "The video is called 'Local Disaster Loses It (Full HD)'. It has a soundtrack."
    ),
    "options": [
        {
            "label": "Laugh at yourself first",
            "description": "Post it yourself, with a better title.",
            "critical_success": "You repost it as 'Me Every Monday'. It's a hit. People say you're relatable. {rival}'s version gets buried under yours.",
            "success": "Laughing it off works. The comments are on your side, and {rival} looks mean.",
            "mild_success": "Some people laugh with you, some at you. It's about even.",
            "mild_failure": "Your joke falls flat. People think you're having another meltdown, about the video.",
            "failure": "Your repost makes the original more popular. {rival} thanks you for the views.",
            "critical_failure": "Someone remixes both videos into a song. It's catchy. It's everywhere. Even the lollipop lady has heard it.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"social": "-M", "stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "reaction_rival_filmed_meltdown"}]},
                    "success": "You've got a series now. You post a trailer for the sequel, and {rival} looks very small beside it.",
                    "failure": "It's the second video. Viewers have subscribed to {rival} for more.",
                }
            ],
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Report the video",
            "description": "There must be a rule about this.",
            "critical_success": "The video is taken down and {rival}'s account is banned for a month. They have to talk to people in real life.",
            "success": "The video comes down after a day. Most people never saw it.",
            "mild_success": "It's taken down, but someone saved a copy. It's quieter, at least.",
            "mild_failure": "The site says the video 'doesn't break any rules'. It has a sad-face emoji.",
            "failure": "Reporting it makes the site recommend it to more people.",
            "critical_failure": "{rival} finds out you reported it and makes a second video about that.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Film {rival} having a meltdown",
            "description": "Annoy them until they explode. On camera.",
            "critical_success": "It takes one comment about their parking. {rival} explodes, magnificently, in the supermarket. Your video gets twice the views of theirs.",
            "success": "You get {rival} ranting at a pigeon. It's not as good as theirs, but it's close.",
            "mild_success": "{rival} gets cross, but only a bit. The video is mostly them sighing.",
            "mild_failure": "{rival} stays perfectly calm. You're the one getting cross, again.",
            "failure": "{rival} turns the camera round. Now there are two videos of you losing it.",
            "critical_failure": "You snap mid-filming. {rival} films you filming. The video is called 'Part Two'.",
            "checks": {"social": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": 25},
            "sets": {"cast": {"rival": "-1"}},
            "failure_sets": {"cast": {"rival": "-1"}},
        },
        {
            "label": "Give Gary the reporter your side",
            "description": "An exclusive. What could go wrong?",
            "critical_failure": "The headline reads 'MELTDOWN MONSTER SPEAKS'. There is a drawing.",
            "failure": "Gary quotes one word of yours, and it's the worst one.",
            "mild_failure": "The piece runs on page nineteen, under a sofa advert.",
            "mild_success": "A fair write-up, for once. People nod at you in the shop.",
            "success": "Gary finds a longer clip showing who started it. It was {rival}. The town turns.",
            "critical_success": "Gary wins a local award for it, {rival} issues a public apology and you get a hamper.",
            "conditions": {"cast": {"reporter": "met"}},
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
