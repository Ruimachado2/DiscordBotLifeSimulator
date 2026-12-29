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
    "description": "For a whole day there has been hammering from the shed. And singing. And, at one point, a noise like a goose arguing with a violin.\n\nThe character is almost finished. Whatever happens next, the mood will end with it. Either they make something legendary, or the mood takes something from them on its way out.",
    "followup_only": True,
    "options": [
        {
            "label": "Let them finish the brass work",
            "description": "Trust the mood. Trust the doorknobs.",
            "critical_success": "They stagger out of the shed holding the Orrery of Small Tuesdays: a clockwork week that never ends, perfect in every tick. People come from miles away to see it.",
            "success": "The Orrery of Small Tuesdays is finished. It's beautiful, it's brass, and it's the cleverest thing in the house.",
            "mild_success": "The Orrery of Small Tuesdays works, though it's always slightly behind. Still: a masterpiece.",
            "mild_failure": "The work collapses at the very last moment. Something in the character's eyes goes out, and then comes back on, wrong.",
            "failure": "The thing they made doesn't work. It doesn't even make sense. They laugh about it for a very long time. Too long.",
            "critical_failure": "The creation explodes in a shower of sparks. The character has not been right since. They've named the toaster Kevin.",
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
                    "success": "Every material was exactly right, and it shows. The Orrery of Small Tuesdays is finished, and it's better than anything they've ever made.",
                    "mild_success": "With the right materials, even a shaky finish holds. The Orrery of Small Tuesdays works, mostly.",
                },
                {
                    "conditions": {
                        "flags": [
                            "fey_wrong_material",
                        ],
                    },
                    "success": "The Orrery of Small Tuesdays is finished, in spite of that business with the materials. One corner is still sulking.",
                    "mild_failure": "Something they were given was never right, and at the very last moment it gives way. The light in their eyes goes out, and comes back on, wrong.",
                    "failure": "The mood said it was the wrong material, and the mood was right. The thing doesn't work. They laugh about it for far too long.",
                },
            ],
        },
        {
            "label": "Let them finish the silver work",
            "description": "The cutlery is singing. Let it.",
            "critical_success": "They step out holding the Silver Lute of Polite Applause. When it's played, every room breaks into warm applause. It is, truly, a legendary thing.",
            "success": "The Silver Lute of Polite Applause is finished. It sounds like forks and moonlight.",
            "mild_success": "The Silver Lute works, mostly. The applause is a bit half-hearted, but it's there.",
            "mild_failure": "The work collapses at the very last moment. Something in the character's eyes goes out, and then comes back on, wrong.",
            "failure": "The thing they made doesn't work. It doesn't even make sense. They laugh about it for a very long time. Too long.",
            "critical_failure": "The creation explodes in a shower of sparks. The character has not been right since. They've named the toaster Kevin.",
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
                    "success": "Every material was exactly right, and it shows. The Silver Lute of Polite Applause is finished, and it's better than anything they've ever made.",
                    "mild_success": "With the right materials, even a shaky finish holds. The Silver Lute of Polite Applause works, mostly.",
                },
                {
                    "conditions": {
                        "flags": [
                            "fey_wrong_material",
                        ],
                    },
                    "success": "The Silver Lute of Polite Applause is finished, in spite of that business with the materials. One corner is still sulking.",
                    "mild_failure": "Something they were given was never right, and at the very last moment it gives way. The light in their eyes goes out, and comes back on, wrong.",
                    "failure": "The mood said it was the wrong material, and the mood was right. The thing doesn't work. They laugh about it for far too long.",
                },
            ],
        },
        {
            "label": "Let them finish the glass work",
            "description": "Colours are pouring out under the door.",
            "critical_success": "They come out wearing the Stained-Glass Crown, and the whole street is bathed in colour. People cry. Some of them are the vicar.",
            "success": "The Stained-Glass Crown is finished. Everyone who sees it smiles without knowing why.",
            "mild_success": "The Stained-Glass Crown is a little wonky, but it still throws the most beautiful light.",
            "mild_failure": "The work collapses at the very last moment. Something in the character's eyes goes out, and then comes back on, wrong.",
            "failure": "The thing they made doesn't work. It doesn't even make sense. They laugh about it for a very long time. Too long.",
            "critical_failure": "The creation explodes in a shower of sparks. The character has not been right since. They've named the toaster Kevin.",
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
                    "success": "Every material was exactly right, and it shows. The Stained-Glass Crown is finished, and it's better than anything they've ever made.",
                    "mild_success": "With the right materials, even a shaky finish holds. The Stained-Glass Crown works, mostly.",
                },
                {
                    "conditions": {
                        "flags": [
                            "fey_wrong_material",
                        ],
                    },
                    "success": "The Stained-Glass Crown is finished, in spite of that business with the materials. One corner is still sulking.",
                    "mild_failure": "Something they were given was never right, and at the very last moment it gives way. The light in their eyes goes out, and comes back on, wrong.",
                    "failure": "The mood said it was the wrong material, and the mood was right. The thing doesn't work. They laugh about it for far too long.",
                },
            ],
        },
        {
            "label": "Let them finish the bottle-top work",
            "description": "Ten thousand bottle tops, clinking.",
            "critical_success": "They clank out in Bottle-Top Armour of the Last Orders, shining like a disco knight. Nothing can hurt them now. Nothing at all.",
            "success": "The Bottle-Top Armour is finished. It's loud, it's shiny and it stops a cricket ball.",
            "mild_success": "The armour is finished, though it rattles when they walk. Still very protective.",
            "mild_failure": "The work collapses at the very last moment. Something in the character's eyes goes out, and then comes back on, wrong.",
            "failure": "The thing they made doesn't work. It doesn't even make sense. They laugh about it for a very long time. Too long.",
            "critical_failure": "The creation explodes in a shower of sparks. The character has not been right since. They've named the toaster Kevin.",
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
                    "success": "Every material was exactly right, and it shows. The Bottle-Top Armour is finished, and it's better than anything they've ever made.",
                    "mild_success": "With the right materials, even a shaky finish holds. The Bottle-Top Armour works, mostly.",
                },
                {
                    "conditions": {
                        "flags": [
                            "fey_wrong_material",
                        ],
                    },
                    "success": "The Bottle-Top Armour is finished, in spite of that business with the materials. One corner is still sulking.",
                    "mild_failure": "Something they were given was never right, and at the very last moment it gives way. The light in their eyes goes out, and comes back on, wrong.",
                    "failure": "The mood said it was the wrong material, and the mood was right. The thing doesn't work. They laugh about it for far too long.",
                },
            ],
        },
        {
            "label": "Slide a sandwich under the door and hope",
            "description": "Feed the artist. Hope for the best.",
            "critical_success": "The sandwich is exactly what the mood needed. Out comes a Baffling Artefact: nobody knows what it is, but it hums, and everyone loves it.",
            "success": "Fed and calm, they finish. It's a Baffling Artefact. It does something. It definitely does something.",
            "mild_success": "They finish something. It's a Baffling Artefact. It mainly sits there, humming quietly.",
            "mild_failure": "The work collapses at the very last moment. Something in the character's eyes goes out, and then comes back on, wrong.",
            "failure": "The thing they made doesn't work. It doesn't even make sense. They laugh about it for a very long time. Too long.",
            "critical_failure": "The creation explodes in a shower of sparks. The character has not been right since. They've named the toaster Kevin.",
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
                    "success": "They eat the sandwich, forgive the bad materials and finish. It's a Baffling Artefact. It does something. Nobody can say what.",
                    "failure": "Even a very good sandwich can't make up for the wrong materials. The thing doesn't work, and they won't stop laughing.",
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
                    "success": "Fed and calm, they finish. It's a Baffling Artefact with, somewhere in the middle, the neighbour's marrow.",
                    "mild_success": "Fed, they finish something. It smells faintly of marrow. It does something, probably.",
                },
            ],
        },
        {
            "label": "Break down the door and stop them",
            "description": "This has gone on long enough.",
            "critical_success": "You break in just in time. The mood lifts like a fog. The character blinks, yawns and asks what day it is. No harm done.",
            "success": "You stop them. The mood fades. They're tired, a bit sad, but entirely themselves.",
            "mild_success": "The mood ends. Nothing was made. They're grumpy about it for a week.",
            "mild_failure": "The mood doesn't like being interrupted. The character sulks for days.",
            "failure": "The mood leaves angrily, slamming every door in the house on its way out. The character is shaken for days.",
            "critical_failure": "The door was holding up the shed. The mood ends in a pile of planks, with the character underneath, unhurt but furious.",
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
