# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   strange_mood_second_material [strange_moods/second_material.py]: any option except give_them_the_run_of_the_kitchen (next day)
# May book:
#   strange_mood_baffling_button [strange_moods/baffling_button.py]: slide_a_sandwich_under_the_door_and_hope on a win (in 14 to 30 days), if its conditions hold
#   strange_mood_pilgrim [strange_moods/pilgrim.py]: any option except break_down_the_door_and_stop_them on a win (in 5 to 12 days)
# --- End of story links ---

# The end of the strange mood: an artefact, or madness.

EVENT = {
    "id": "strange_mood_creation",
    "title": "The Shed Door Is Locked",
    "description": "For a whole day there has been hammering from the shed. And singing. And, at one point, a noise like a goose arguing with a violin.\n\nYou are almost finished. Whatever happens next, the mood will end with it. Either you make something legendary, or the mood takes something from you as it leaves.",
    "followup_only": True,
    "options": [
        {
            "label": "Finish the brass work",
            "key": "let_them_finish_the_brass_work",
            "description": "Trust the mood. Trust the doorknobs.",
            "critical_success": "You stagger out of the shed holding the Orrery of Small Tuesdays: a clockwork week that never ends, perfect in every tick. People come from miles away to see it.",
            "success": "The Orrery of Small Tuesdays is finished. It's beautiful, it's brass, and it's the cleverest thing in the house.",
            "mild_success": "The Orrery of Small Tuesdays works, though it's always slightly behind. Still: a masterpiece.",
            "mild_failure": "The work collapses at the very last moment. Something in your eyes goes out, and then comes back on, wrong.",
            "failure": "The thing you made doesn't work. It doesn't even make sense. You laugh about it for a very long time. Too long.",
            "critical_failure": "The creation explodes in a shower of sparks. You have not been right since. You've named the toaster Kevin.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "stress": "-L"},
            "failure_effects": {"stress": "+L", "happiness": "-M"},
            "conditions": {"flags": ["fey_brass"]},
            "sets": {
                "flags": [
                    "item_artefact_orrery",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ]
            },
            "failure_sets": {
                "flags": [
                    "gone_mad",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ]
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "fey_inspired",
                            "-fey_wrong_material",
                        ],
                    },
                    "success": "Every material was exactly right, and it shows. The Orrery of Small Tuesdays is finished, and it's better than anything you've ever made.",
                    "mild_success": "With the right materials, even a shaky finish holds. The Orrery of Small Tuesdays works, mostly.",
                },
                {
                    "conditions": {
                        "flags": [
                            "fey_wrong_material",
                        ],
                    },
                    "success": "The Orrery of Small Tuesdays is finished, in spite of that business with the materials. One corner is still sulking.",
                    "mild_failure": "Something you were given was never right, and at the very last moment it breaks. The light in your eyes goes out, and comes back on, wrong.",
                    "failure": "The mood said it was the wrong material, and the mood was right. The thing doesn't work. You laugh about it for far too long.",
                },
            ],
        },
        {
            "label": "Finish the silver work",
            "key": "let_them_finish_the_silver_work",
            "description": "The cutlery is singing. Let it.",
            "critical_success": "You step out holding the Silver Lute of Polite Applause. When it's played, every room breaks into warm applause. It is, truly, a legendary thing.",
            "success": "The Silver Lute of Polite Applause is finished. It sounds like forks and moonlight.",
            "mild_success": "The Silver Lute works, mostly. The applause is a bit half-hearted, but it's there.",
            "mild_failure": "The work collapses at the very last moment. Something in your eyes goes out, and then comes back on, wrong.",
            "failure": "The thing you made doesn't work. It doesn't even make sense. You laugh about it for a very long time. Too long.",
            "critical_failure": "The creation explodes in a shower of sparks. You have not been right since. You've named the toaster Kevin.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "-L"},
            "failure_effects": {"stress": "+L", "happiness": "-M"},
            "conditions": {"flags": ["fey_silver"]},
            "sets": {
                "flags": [
                    "item_artefact_lute",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ]
            },
            "failure_sets": {
                "flags": [
                    "gone_mad",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ]
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "fey_inspired",
                            "-fey_wrong_material",
                        ],
                    },
                    "success": "Every material was exactly right, and it shows. The Silver Lute of Polite Applause is finished, and it's better than anything you've ever made.",
                    "mild_success": "With the right materials, even a shaky finish holds. The Silver Lute of Polite Applause works, mostly.",
                },
                {
                    "conditions": {
                        "flags": [
                            "fey_wrong_material",
                        ],
                    },
                    "success": "The Silver Lute of Polite Applause is finished, in spite of that business with the materials. One corner is still sulking.",
                    "mild_failure": "Something you were given was never right, and at the very last moment it breaks. The light in your eyes goes out, and comes back on, wrong.",
                    "failure": "The mood said it was the wrong material, and the mood was right. The thing doesn't work. You laugh about it for far too long.",
                },
            ],
        },
        {
            "label": "Finish the glass work",
            "key": "let_them_finish_the_glass_work",
            "description": "Colours are pouring out under the door.",
            "critical_success": "You come out wearing the Stained-Glass Crown, and the whole street is bathed in colour. People cry. Some of them are the vicar.",
            "success": "The Stained-Glass Crown is finished. Everyone who sees it smiles without knowing why.",
            "mild_success": "The Stained-Glass Crown is a little wonky, but it still throws the most beautiful light.",
            "mild_failure": "The work collapses at the very last moment. Something in your eyes goes out, and then comes back on, wrong.",
            "failure": "The thing you made doesn't work. It doesn't even make sense. You laugh about it for a very long time. Too long.",
            "critical_failure": "The creation explodes in a shower of sparks. You have not been right since. You've named the toaster Kevin.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "stress": "-L"},
            "failure_effects": {"stress": "+L", "happiness": "-M"},
            "conditions": {"flags": ["fey_glass"]},
            "sets": {
                "flags": [
                    "item_artefact_crown",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ]
            },
            "failure_sets": {
                "flags": [
                    "gone_mad",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ]
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "fey_inspired",
                            "-fey_wrong_material",
                        ],
                    },
                    "success": "Every material was exactly right, and it shows. The Stained-Glass Crown is finished, and it's better than anything you've ever made.",
                    "mild_success": "With the right materials, even a shaky finish holds. The Stained-Glass Crown works, mostly.",
                },
                {
                    "conditions": {
                        "flags": [
                            "fey_wrong_material",
                        ],
                    },
                    "success": "The Stained-Glass Crown is finished, in spite of that business with the materials. One corner is still sulking.",
                    "mild_failure": "Something you were given was never right, and at the very last moment it breaks. The light in your eyes goes out, and comes back on, wrong.",
                    "failure": "The mood said it was the wrong material, and the mood was right. The thing doesn't work. You laugh about it for far too long.",
                },
            ],
        },
        {
            "label": "Finish the bottle-top work",
            "key": "let_them_finish_the_bottle_top_work",
            "description": "Ten thousand bottle tops, clinking.",
            "critical_success": "You clank out in Bottle-Top Armour of the Last Orders, shining like a disco knight. Nothing can hurt you now. Nothing at all.",
            "success": "The Bottle-Top Armour is finished. It's loud, it's shiny and it stops a cricket ball.",
            "mild_success": "The armour is finished, though it rattles when you walk. Still very protective.",
            "mild_failure": "The work collapses at the very last moment. Something in your eyes goes out, and then comes back on, wrong.",
            "failure": "The thing you made doesn't work. It doesn't even make sense. You laugh about it for a very long time. Too long.",
            "critical_failure": "The creation explodes in a shower of sparks. You have not been right since. You've named the toaster Kevin.",
            "checks": {"health": 1},
            "effects": {"happiness": "+L", "stress": "-L"},
            "failure_effects": {"stress": "+L", "happiness": "-M"},
            "conditions": {"flags": ["fey_bottletops"]},
            "sets": {
                "flags": [
                    "item_artefact_armour",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ]
            },
            "failure_sets": {
                "flags": [
                    "gone_mad",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ]
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "fey_inspired",
                            "-fey_wrong_material",
                        ],
                    },
                    "success": "Every material was exactly right, and it shows. The Bottle-Top Armour is finished, and it's better than anything you've ever made.",
                    "mild_success": "With the right materials, even a shaky finish holds. The Bottle-Top Armour works, mostly.",
                },
                {
                    "conditions": {
                        "flags": [
                            "fey_wrong_material",
                        ],
                    },
                    "success": "The Bottle-Top Armour is finished, in spite of that business with the materials. One corner is still sulking.",
                    "mild_failure": "Something you were given was never right, and at the very last moment it breaks. The light in your eyes goes out, and comes back on, wrong.",
                    "failure": "The mood said it was the wrong material, and the mood was right. The thing doesn't work. You laugh about it for far too long.",
                },
            ],
        },
        {
            "label": "Stop for a sandwich and hope",
            "key": "slide_a_sandwich_under_the_door_and_hope",
            "description": "Even artists need to eat.",
            "critical_success": "The sandwich is exactly what the mood needed. Out comes a Baffling Artefact: nobody knows what it is, but it hums, and everyone loves it.",
            "success": "Fed and calm, you finish. It's a Baffling Artefact. It does something. It definitely does something.",
            "mild_success": "You finish something. It's a Baffling Artefact. It mainly sits there, humming quietly.",
            "mild_failure": "The work collapses at the very last moment. Something in your eyes goes out, and then comes back on, wrong.",
            "failure": "The thing you made doesn't work. It doesn't even make sense. You laugh about it for a very long time. Too long.",
            "critical_failure": "The creation explodes in a shower of sparks. You have not been right since. You've named the toaster Kevin.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+L"},
            "sets": {
                "flags": [
                    "item_artefact_baffling",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ]
            },
            "failure_sets": {
                "flags": [
                    "gone_mad",
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ]
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "fey_wrong_material",
                        ],
                    },
                    "success": "You eat the sandwich, forgive the bad materials and finish. It's a Baffling Artefact. It does something. Nobody can say what.",
                    "failure": "Even a very good sandwich can't make up for the wrong materials. The thing doesn't work, and you can't stop laughing.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "strange_mood_second_material",
                                "option": "steal_the_neighbour_s_prize_marrow",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "Fed and calm, you finish. It's a Baffling Artefact with, somewhere in the middle, the neighbour's marrow.",
                    "mild_success": "Fed, you finish something. It smells faintly of marrow. It does something, probably.",
                },
            ],
        },
        {
            "label": "Stop before it goes too far",
            "key": "break_down_the_door_and_stop_them",
            "description": "This has gone on long enough.",
            "critical_success": "Someone breaks the door down just in time. The mood lifts like a fog. You blink, yawn and ask what day it is. No harm done.",
            "success": "You stop. The mood fades. You're tired, a bit sad, but completely yourself.",
            "mild_success": "The mood ends. Nothing was made. You're grumpy about it for a week.",
            "mild_failure": "The mood doesn't like being stopped. You sulk for days.",
            "failure": "The mood leaves angrily, slamming every door in the house on its way out. You are shaken for days.",
            "critical_failure": "The door was holding up the shed. The mood ends in a pile of planks, with you underneath, unhurt but furious.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {
                "flags": [
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ]
            },
            "failure_sets": {
                "flags": [
                    "-in_strange_mood",
                    "-fey_inspired",
                    "-fey_wrong_material",
                    "-fey_brass",
                    "-fey_silver",
                    "-fey_glass",
                    "-fey_bottletops",
                ]
            },
        },
    ],
}
