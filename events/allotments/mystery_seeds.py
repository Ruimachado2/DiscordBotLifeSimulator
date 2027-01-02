# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   allot_purple_harvest [allotments/purple_harvest.py]: plant_them_anyway on a win (in 4 to 9 days)
# --- End of story links ---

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
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Wait for Wednesday",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_purple_harvest",
                                "option": "wait_for_a_wednesday",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've waited for a Wednesday before and you know it pays. The best beans of your life.",
                    "critical_failure": "On Wednesday the packet says 'Not Wednesdays either', which after last time feels like it's aimed at you.",
                },
            ],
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
            "critical_success": "You find it is a very old kind of pea that was thought lost, and a collector gladly pays you well for a few.",
            "success": "You learn an enormous amount about seeds and nothing about these ones.",
            "mild_success": "You narrow it down to 'plant'.",
            "mild_failure": "The only page on the subject has been torn out.",
            "failure": "You read all night about a plant disease and now you see it everywhere.",
            "critical_failure": "While you read, the packet leaves. There are little tracks.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "money_gained": {"critical_success": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_waiting_list",
                                "option": "ask_the_old_hands_for_advice",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The old hands told you about packets like this. You learn a great deal, mostly to leave Tuesdays alone.",
                }
            ],
        },
    ],
}
