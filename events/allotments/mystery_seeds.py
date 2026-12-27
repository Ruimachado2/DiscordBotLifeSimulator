# Seeds in a Plain Packet

EVENT = {
    "id": "allot_mystery_seeds",
    "title": "Seeds in a Plain Packet",
    "description": (
        "You are passing the allotments when you find a seed packet with no picture and no name pinned to the gate. "
        "On the back, in careful handwriting: 'Not Tuesdays.' It is Tuesday."
    ),
    "options": [
        {
            "label": "Plant them anyway",
            "description": "Rules are for people who know the reason.",
            "critical_success": "By evening you have a vine bearing perfectly ripe strawberries and one very nice hat.",
            "success": "Something cheerful and purple comes up and smells of birthday cake.",
            "mild_success": "A few shoots appear. They lean towards you, which is nice, mostly.",
            "mild_failure": "Nothing grows, but the soil sighs.",
            "failure": "It comes up as nettles with attitude.",
            "critical_failure": "It grows, it looks at you, and something in the pollen makes itself at home.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "critical_failure_sets": {"flags": ["mut_random"]},
        },
        {
            "label": "Wait for Wednesday",
            "description": "Patience, for once.",
            "critical_success": "Wednesday's planting wins you the admiration of every grower on the site.",
            "success": "You plant them on Wednesday and get the best beans of your life.",
            "mild_success": "Respectable beans. Nothing to write home about.",
            "mild_failure": "You forget until Friday, and Friday beans are small.",
            "failure": "A mouse, unbothered by days of the week, eats the lot.",
            "critical_failure": "On Wednesday the packet says 'Not Wednesdays either.'",
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Look them up",
            "description": "There must be a book about this.",
            "critical_success": "You identify a lost heritage pea and a collector gladly takes a few for a handsome sum.",
            "success": "You learn an enormous amount about seeds and nothing about these ones.",
            "mild_success": "You narrow it down to 'plant'.",
            "mild_failure": "The only page on the subject has been torn out.",
            "failure": "You read all night about blight and now cannot stop seeing it.",
            "critical_failure": "While you read, the packet leaves. There are little tracks.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "money_gained": {"critical_success": "+M"},
        },
    ],
}
