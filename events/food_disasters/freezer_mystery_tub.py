# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   tub_hum [food_disasters/tub_hum.py]: put_it_back_and_say_nothing on a loss (in 2 to 6 days)
#   tub_owner [food_disasters/tub_owner.py]: defrost_it_and_find_out on a win (in 2 to 6 days)
# --- End of story links ---

# The Unlabelled Tub

EVENT = {
    "id": "food_freezer_mystery_tub",
    # Drawn often: several stories branch from it.
    "weight": 10,
    "title": "The Unlabelled Tub",
    "description": "At the back of the freezer is a tub with no label, no date and a thick fur of frost. It might be stew. It might be ice cream. It might be, as someone once claimed, 'something I'm saving'.\n\nIt is dinner time. You are hungry. The tub is humming, very quietly, which freezers don't usually do.",
    "options": [
        {
            "label": "Defrost it and find out",
            "description": "Courage and a microwave.",
            "critical_failure": "The tub thaws into something that looks at you. You close the microwave and leave the house for the evening.",
            "failure": "The tub turns out to be gravy from a long-ago Christmas. It tastes of regret and old sprouts.",
            "mild_failure": "It's stew, or a close cousin. It's edible, but with a faint tang of freezer.",
            "mild_success": "It's a perfectly respectable chilli. You eat it by the spoonful and feel a bit proud.",
            "success": "It's the soup of your dreams: a vintage vegetable broth with a hint of thyme. You make a mental note to find out who made it.",
            "critical_success": "It's your grandmother's secret recipe, lost for years. You nearly cry into the bowl. It is divine.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Ask around about who owns it",
            "key": "ask_the_household_who_owns_it",
            "description": "Detective work. Frozen peas as evidence.",
            "critical_failure": "Everyone who has ever stood in your kitchen denies owning the tub, then, as one, they all back away from it. The mood gets very tense.",
            "failure": "Nobody claims the tub, but everybody has views on how you keep a freezer. It takes all night.",
            "mild_failure": "One person claims it, then changes their mind, then changes it back. You decide to eat toast.",
            "mild_success": "A friend admits it's theirs and gives it to you as a gift. A bit of a hot potato, or a cold one.",
            "success": "The owner is found: your auntie, who left it years ago, and is delighted you've asked. A pleasant call follows.",
            "critical_success": "The owner turns out to be a friend who left it as a surprise gift for you. It's a lasagne, and it's superb.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "{partner} goes very quiet, then admits it's the first thing they ever cooked for you, saved. You defrost it together.",
                    "failure": "{partner} says it isn't theirs, in a tone that starts an argument about the whole freezer.",
                    "mild_success": "{partner} thinks it might be soup. You have toast and a nice chat.",
                },
            ],
        },
        {
            "label": "Eat something else",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_marmalade",
                                "option": "make_marmalade",
                                "outcome": ["mild_success", "success"],
                            }
                        ]
                    },
                    "success": "Cheese on toast with a spoonful of your orangery marmalade. It tastes of July. The tub hums along.",
                    "mild_success": "Toast and the orangery marmalade. Simple, sticky and a quiet victory over the tub.",
                },
            ],
            "description": "Cheese on toast. Always safe.",
            "critical_failure": "You make cheese on toast and burn it so badly the smoke alarm sings. The tub hums in the dark, smug.",
            "failure": "The bread is stale, the cheese is a rind. You have dry toast and a feeling of defeat.",
            "mild_failure": "A fine, if forgettable, bit of cheese on toast. The tub hums on. You do not look at it.",
            "mild_success": "Cheese on toast, perfectly browned. Simple, warm and a quiet victory.",
            "success": "The cheese melts like a dream and you add a splash of something spicy. A great dinner.",
            "critical_success": "You make the best cheese on toast of your life. You eat it feeling like a master chef, while the tub stays quiet, ashamed.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Put it back and say nothing",
            "description": "Let the tub keep its secrets.",
            "critical_failure": "You put the tub back and it hums louder. All night. You do not sleep, and you will not open that freezer again.",
            "failure": "You put the tub back, but its hum seems to follow you. A faint chill hangs around the house until morning.",
            "mild_failure": "You put it back. The hum fades and you're left with a vague sense that you made the right choice, or the wrong one.",
            "mild_success": "You put the tub back and the hum stops. The house feels easier, and you tell nobody.",
            "success": "You close the freezer and the whole house seems lighter. Whatever was in there appreciates your discretion.",
            "critical_success": "You close the freezer and, in the morning, find a small thank-you note stuck on the door in frost. 'Cheers.'",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+XS"},
        },
        {
            "label": "Ask the little people in the freezer",
            "description": "They've been living next to it.",
            "conditions": {
                "happened": [
                    {
                        "event": "wx_freezer_lodgers",
                        "option": "take_them_home_again",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "It's their wedding cake, saved for a special occasion, and you are it. You get the whole top tier, which is one mouthful and magnificent.",
            "success": "A very small spokesperson says it is soup, and safe, and theirs to give. It's lovely soup.",
            "mild_success": "They think it's gravy. They're nearly right.",
            "mild_failure": "They've been told not to say.",
            "failure": "They hold a dance about it and you learn nothing.",
            "critical_failure": "It's their winter store. They move the drawer's border to include your ice cream.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
