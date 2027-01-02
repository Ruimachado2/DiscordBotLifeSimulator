# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   altar_spider_aunts [altar/spider_aunts.py]: name_every_one_of_them on a win (in 6 to 16 days)
# --- End of story links ---

# The spider aunts repay being named.

EVENT = {
    "id": "altar_spider_cardigan",
    "title": "The Aunts Have Been Knitting",
    "description": "Ever since you named the babies, the airing cupboard has been clicking all night. This morning Auntie Jean and roughly two hundred small relatives present you with a cardigan. It is silver, it is enormous, and every stitch is somebody. They are waiting for you to try it on.",
    "faction": None,
    "once": True,
    "after": {
        "event": "altar_spider_aunts",
        "option": "name_every_one_of_them",
        "outcome": "win",
        "in_days": [6, 16],
    },
    "options": [
        {
            "label": "Wear it out in public",
            "description": "They'll be so proud.",
            "critical_success": "It catches the light and people stop in the street. A shop offers you a modelling job on the spot, and the aunts hang from the lampposts, sobbing.",
            "success": "Everyone asks where you got it. 'Family,' you say, and the cardigan wriggles with pleasure.",
            "mild_success": "It's very warm and only slightly alive. You get through the day.",
            "mild_failure": "One sleeve goes off on its own halfway round the shop.",
            "failure": "It unravels at the bus stop into several hundred relatives. The bus does not stop.",
            "critical_failure": "It tightens whenever you say anything about spiders. You find this out more than once.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"social": "-S", "stress": "+XS"},
        },
        {
            "label": "Wear it at home only",
            "description": "Only for special times. Very private ones.",
            "critical_success": "It's the warmest thing ever made. You sleep in it, and wake up healthier than you have in weeks.",
            "success": "You spend the evening in it with a cup of tea. An aunt does up the top button.",
            "mild_success": "Cosy, if a bit fidgety.",
            "mild_failure": "It keeps trying to come to the door when someone knocks.",
            "failure": "It itches in two hundred separate places.",
            "critical_failure": "You fall asleep in it and wake up cocooned to the sofa.",
            "checks": {"happiness": 1},
            "effects": {"health": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Knit them something back",
            "description": "Very small. Very many.",
            "critical_success": "Two hundred tiny bobble hats. There is a silence, then eight hundred eyes well up. Grizelda asks, stiffly, whether there's one going spare.",
            "success": "A long, thin communal scarf goes down wonderfully. Auntie Jean wears the end.",
            "mild_success": "You manage a dozen hats. They share.",
            "mild_failure": "You drop a stitch and somebody's nephew gets stuck in it.",
            "failure": "Your knitting is so bad they quietly take the needles off you.",
            "critical_failure": "You knit an aunt into the scarf. It takes all night to get her out.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"goddess": "+2"}},
        },
        {
            "label": "Lay it on Grizelda's altar",
            "description": "She must get cold, being stone.",
            "critical_success": "She puts it on. She actually puts it on. She is so pleased she pretends to be furious for a full hour.",
            "success": "The cardigan is gone by morning, and the statue looks warm and pleased with itself.",
            "mild_success": "She takes it, and complains about the colour.",
            "mild_failure": "It doesn't fit over her folded arms, and she won't unfold them.",
            "failure": "'Secondhand?' says a voice. The cardigan comes back inside out.",
            "critical_failure": "She sneezes at it, and the aunts are so offended they blame you.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "sets": {"rep": {"goddess": "+3"}},
            "failure_sets": {"rep": {"goddess": "-1"}},
        },
    ],
}
