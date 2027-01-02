# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   post_grand_reopening [post_office/grand_reopening.py]: collect_signatures on a win (in 6 to 15 days); march_on_the_council on a big win (in 6 to 15 days)
# --- End of story links ---

# Save Our Post Office

EVENT = {
    "id": "post_save_the_post_office",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Save Our Post Office",
    "description": "A notice on the door says the post office is to be replaced by a locker. The postmistress has made a petition and is looking straight at you.",
    "options": [
        {
            "label": "Collect signatures",
            "description": "Door to door with a clipboard.",
            "critical_success": "You get every name in town and a few from elsewhere. The locker is cancelled and there's a plaque with your face.",
            "success": "Four hundred signatures. The council agrees to think very hard, then gives in.",
            "mild_success": "You get the locker moved round the side. The post office just about survives.",
            "mild_failure": "Most people sign as 'Mickey Mouse'.",
            "failure": "You lose the clipboard on the bus.",
            "critical_failure": "You've been collecting signatures in favour of the locker.",
            "checks": {
                "social": 1,
                "fitness": 1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+S",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
            "critical_success_sets": {
                "rep": {
                    "neighbours": "+2",
                },
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_forty_years_late",
                                "option": "deliver_it_yourself",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "Number 9 signs first and tells the whole street what you did with that letter. Four hundred signatures.",
                    "failure": "You stop at number 9 for cake, leave the clipboard there and lose an afternoon.",
                },
                {
                    "conditions": {
                        "flags": ["elected_councillor"],
                    },
                    "success": "A councillor with a clipboard is hard to refuse. Four hundred signatures, and the council agrees with itself.",
                },
            ],
        },
        {
            "label": "March on the council",
            "description": "Bring a banner and sandwiches.",
            "critical_success": "The councillors weep, save the post office and offer you a paid seat on the Committee of Letters.",
            "success": "Your banner makes the evening news and the plan is quietly dropped.",
            "mild_success": "They promise a review of the review.",
            "mild_failure": "You march to the wrong building and protest outside a dentist.",
            "failure": "Your banner reads SAVE OUR POT OFFICE.",
            "critical_failure": "You glue yourself to Mayor {mayor}'s door and pay to have it unstuck.",
            "difficulty": "hard",
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "rep": {
                    "council": "-1",
                },
            },
            "failure_sets": {
                "rep": {
                    "council": "-1",
                },
                "flags": ["mood_humiliated"],
            },
        },
        {
            "label": "Buy a great many stamps",
            "description": "Keep the takings up.",
            "critical_success": "Your heroic purchase tips the accounts, saves the shop and includes one rare stamp worth far more than you spent.",
            "success": "The takings look splendid and the postmistress kisses your forehead.",
            "mild_success": "It buys them another month.",
            "mild_failure": "You've bought stamps for a price that went out last week.",
            "failure": "The locker sells them cheaper.",
            "critical_failure": "You leave the whole lot in the rain and have a solid brick of stamps.",
            "effects": {
                "money": "-S",
                "happiness": "+M",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Lose the closure file",
            "key": "member_lose_the_closure_file",
            "description": "Things go missing at work. Some of them on purpose.",
            "critical_success": "The file goes behind a radiator for ever. The postmistress guesses, says nothing and gives you free stamps for life.",
            "success": "No file, no closure. The locker is quietly sent back.",
            "mild_success": "The file is lost until spring, which buys some time.",
            "mild_failure": "It's found by lunch, with your biscuit crumbs in it.",
            "failure": "There was a copy. There's always a copy. Ms Hartigan would like a word about it.",
            "critical_failure": "You lose the petition and keep the closure file.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "intelligence": 1,
            },
            "conduct": "shifty",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "standing": {
                "critical_success": {
                    "neighbours": "+2",
                },
                "success": {
                    "neighbours": "+1",
                },
                "failure": {
                    "council": "-1",
                },
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
        },
    ],
}
