# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_faction_appliances_helping [factions/after_faction_appliances_helping.py]: let_them_run_the_house on a win (in 2 to 8 days)
# --- End of story links ---

# Friendly visit: the appliances like the character.

EVENT = {
    "id": "faction_appliances_helping",
    "title": "The House Has Been Busy",
    "description": "You come home to find the hoovering done, the dishes washed and a hot bath running. The washing machine is folding your clothes. You didn't know it could fold.\n\nWord has spread among the appliances that you're good to them. They want to say thank you.",
    "faction": "appliances",
    "conditions": {"rep": {"appliances": {"min": 4}}},
    "weight": 2,
    "options": [
        {
            "label": "Let them run the house",
            "description": "They clearly want to.",
            "critical_success": "Your home runs like a dream. The fridge orders your shopping, the kettle knows your moods. Life is very easy now.",
            "success": "The appliances take over the chores. You get your evenings back.",
            "mild_success": "They do most things well. The iron is a little too enthusiastic about creases.",
            "mild_failure": "The hoover and the dishwasher fight about who does the kitchen.",
            "failure": "The appliances join a union and demand weekends off.",
            "critical_failure": "The microwave declares itself king of the kitchen. Not everyone agrees.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Throw them a party",
            "description": "Fresh batteries for everyone.",
            "critical_success": "A glorious night: the stereo DJs, the lights dance, the toaster gives a speech. They will never forget it.",
            "success": "The appliances love it. Everything in the house hums happily for a week.",
            "mild_success": "A nice party, though the smoke alarm went off twice. It was joining in.",
            "mild_failure": "You blow a fuse. The party ends in darkness and confusion.",
            "failure": "The blender gets drunk on electricity and says some very rude things.",
            "critical_failure": "The party overloads the wiring. The house is dark and the appliances are very sorry.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "money": "-S"},
            "failure_effects": {"money": "-M"},
            "sets": {"rep": {"appliances": "+1"}},
            "text_variants": [
                {
                    "conditions": {"flags": ["pet_toaster"]},
                    "success": "Crumbles makes the speech and the toast. Everything in the house hums for a week.",
                    "failure": "The blender tells Crumbles what it really thinks of crumpets. Nobody can take it back.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_chatty_toaster",
                                "option": "hear_it_out",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The toaster from the charity shop is spoken of highly. Everything in the house hums for a week.",
                },
            ],
        },
        {
            "label": "Unplug them all and do it yourself",
            "description": "This is getting a bit weird.",
            "critical_success": "They understand. They're a bit hurt, but they respect you for it, and the house is very peaceful.",
            "success": "You unplug them. The silence is nice, honestly.",
            "mild_success": "You do the dishes by hand. The dishwasher watches. You can feel it watching.",
            "mild_failure": "The appliances take it badly. The kettle won't boil for days.",
            "failure": "You unplug the fridge. Everything in it goes bad. It wasn't a good plan.",
            "critical_failure": "As you reach for the last plug, every light in the house flickers at once. You understand the warning.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20},
            "sets": {"rep": {"appliances": "-2"}},
            "money_lost": {"failure": "-S"},
        },
    ],
}
