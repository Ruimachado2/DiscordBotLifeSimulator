# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_home_mystery_smell [home_life/after_home_mystery_smell.py]: learn_to_live_with_it on a win (in 2 to 8 days)
#   after_home_mystery_smell_badly [home_life/after_home_mystery_smell_badly.py]: learn_to_live_with_it on a loss (in 2 to 8 days)
# --- End of story links ---

# The Mystery Smell

EVENT = {
    "id": "home_mystery_smell",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Mystery Smell",
    "description": (
        "There is a smell in the house. Not a bad smell, exactly. More of a "
        "smell that has opinions. It is strongest in the hallway, fainter in "
        "the kitchen, and absent from the one room you'd have bet on.\n\n"
        "You have sniffed every cupboard. The smell has not been moved."
    ),
    "options": [
        {
            "label": "Hunt it down",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_forgotten_mug",
                                "option": "pretend_you_never_saw_it",
                                "outcome": "win",
                            }
                        ]
                    },
                    "mild_success": "You know, deep down, about the mug. You clear the hallway and leave the mug out of it.",
                    "success": "It's the mug. The one you pretended not to see. You face it at last, and the house can breathe.",
                },
                {
                    "conditions": {
                        "flags": [
                            "goose_lodger",
                        ],
                    },
                    "success": "You follow your nose to the goose's nest behind the coats. Case closed, window open.",
                    "failure": "It's the goose. You know it's the goose. It knows you know. It does not move.",
                },
            ],
            "description": "Nose to the skirting boards.",
            "critical_success": "You find it behind the radiator: a single forgotten satsuma from a better decade. You bin it, open every window and feel like a detective.",
            "success": "After an hour on your hands and knees you find a bag of old gym kit under the stairs. Case closed, bag in the bin.",
            "mild_success": "You track it to the bottom of a drawer and bin something. The smell is weaker, though you aren't sure that was the culprit.",
            "mild_failure": "You find three other smells while looking for the first one. None of them are the right one.",
            "failure": "You sniff so many cupboards that you can no longer smell anything at all. You can't tell whether it has gone.",
            "critical_failure": "You follow it to the back of the fridge and open a tub you should have left shut. You spend the evening lying on the floor.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Light a candle",
            "description": "Cover it up with something called 'Fresh Linen'.",
            "critical_success": "The candle blends with the smell to make something rather lovely. Guests ask what it is. You say 'a blend'.",
            "success": "The candle does the job and the house smells of linen, with only a faint background note of mystery.",
            "mild_success": "The candle helps for an hour, then the two smells settle into a sort of truce.",
            "mild_failure": "The candle and the smell combine into a third smell, which is somehow worse than both.",
            "failure": "You light four candles. The smell is still there, but now it's wearing a floral hat.",
            "critical_failure": "The smell was gas. The candle finds this out first, and you find out a moment later, along with the windows, the roof and two gardens.",
            "deadly": "Lit a scented candle to cover what was in fact gas",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "stress": "-S"},
        },
        {
            "label": "Blame someone else",
            "conduct": "shifty",
            "description": "It was already like this when you moved in. Allegedly.",
            "critical_success": "Everyone agrees it must have been the previous tenants. A weight lifts, and so does the smell, somehow.",
            "success": "You make such a confident case that the others start to apologise for it. You accept graciously.",
            "mild_success": "Nobody believes you, but nobody has a better theory, so the matter is dropped.",
            "mild_failure": "Someone sniffs your coat and goes quiet. It is not the coat. They sniff again anyway.",
            "failure": "You blame a friend, who then proves the smell was there before they visited. They bring a spreadsheet.",
            "critical_failure": "You blame the neighbour in the group chat. They are in the group chat. Several people are now looking at you.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "standing": {"critical_failure": {"neighbours": "-2"}},
        },
        {
            "text_variants": [
                {
                    "conditions": {"pets": {"min": 1}},
                    "success": "After a few days you stop noticing it. {pet} never does, and goes to sit in the hallway to enjoy it.",
                    "failure": "A visitor says 'is that you?' on the doorstep. You blame {pet}, who hears, and remembers.",
                }
            ],
            "label": "Learn to live with it",
            "description": "It is a part of the house now. Give it a name.",
            "critical_success": "You name the smell Gordon and grow so fond of it that the house feels empty without him. You sleep very well.",
            "success": "After a few days you stop noticing it. This is either acceptance or a medical issue, and you choose not to ask.",
            "mild_success": "You adjust, mostly. You still hold your breath in the hallway, but you consider it good cardio.",
            "mild_failure": "You get used to it, then come home from a weekend away and it hits you like a wall.",
            "failure": "A visitor says 'is that you?' on the doorstep. You laugh it off and hide for the rest of the evening.",
            "critical_failure": "The smell is a gas leak in the polite sense of the word. The engineer finds the cause in four minutes and charges for the hour.",
            "checks": {"health": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+S", "stress": "-S"},
        },
    ],
}
