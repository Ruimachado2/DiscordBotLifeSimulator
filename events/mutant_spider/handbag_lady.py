# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   spider_hero [mutant_spider/trouble_in_the_alley.py]: step_in on a win (in 2 to 7 days)
# --- End of story links ---

# The Lady From the Alley

EVENT = {
    "id": "spider_handbag_lady",
    "title": "The Lady From the Alley",
    "description": "The old woman you saved in the alley has tracked you down. She has a cake tin, a long memory and a list of other things that need doing.",
    "after": {
        "event": "spider_hero",
        "option": "step_in",
        "outcome": "win",
        "in_days": [
            2,
            7,
        ],
    },
    "once": True,
    "conditions": {
        "flags": ["spider_powers"],
    },
    "options": [
        {
            "label": "Take on the list",
            "description": "Cat, gutter, lid of the jam.",
            "critical_success": "You are finished by lunch, ceiling and all. She pushes her tin of savings at you and will not let you say no.",
            "success": "Every job done, with cake between each.",
            "mild_success": "Most of the list. The jam lid defeats you.",
            "mild_failure": "The cat doesn't want rescuing.",
            "failure": "You come off the gutter in front of her whole bridge club.",
            "critical_failure": "You pull her gutter down, and pay for it.",
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -15,
            },
        },
        {
            "label": "Just eat the cake",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "tech_derek_loaf",
                                "option": "offer_to_bake_it_with_him",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Two slices, and you talk recipes like someone who has baked with Derek.",
                    "failure": "You mention how Derek would have done it, and she keeps calling you by the wrong name on purpose.",
                },
            ],
            "description": "A portion fit for a hero.",
            "critical_success": "It's the best cake you've ever had, and she writes the recipe down for you, something she has never done.",
            "success": "Two slices and a very good story about a bus conductor.",
            "mild_success": "A nice slice and a long look at some photographs.",
            "mild_failure": "It's seed cake.",
            "failure": "She keeps calling you by the wrong name.",
            "critical_failure": "She thinks you're a different person and asks for the cake back.",
            "difficulty": "easy",
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
        },
        {
            "label": "Deny everything",
            "conduct": "shifty",
            "description": "Secret identity.",
            "critical_success": "You're so convincing that she apologises and gives you the cake for your trouble.",
            "success": "She winks. 'Of course not, dear.' Your secret is safe.",
            "mild_success": "She nearly believes you.",
            "mild_failure": "She points out the web on your sleeve.",
            "failure": "She tells the queue at the post office that you're shy.",
            "critical_failure": "She tells the local paper you're shy. With a photo.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
