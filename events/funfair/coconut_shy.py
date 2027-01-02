# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fair_coconut_at_home [funfair/coconut_at_home.py]: throw_as_hard_as_you_can on high success (in 1 to 4 days)
# --- End of story links ---

# The Immovable Coconut

EVENT = {
    "id": "fair_coconut_shy",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Immovable Coconut",
    "description": (
        "Three balls, six coconuts, and a stallholder who has never been seen to replace one. "
        "The middle coconut has moss on it."
    ),
    "options": [
        {
            "label": "Throw as hard as you can",
            "description": "Brute force.",
            "critical_success": "The coconut with moss on it flies off its post. The stallholder sits down heavily and pays you not to have another go.",
            "success": "A coconut falls! It's a genuine coconut, and it's yours.",
            "mild_success": "A coconut wobbles and reconsiders. You get a consolation lolly.",
            "mild_failure": "Three clean misses into the canvas.",
            "failure": "Something in your shoulder goes ping.",
            "critical_failure": "The ball bounces off the moss and back into the hot tea of a woman who expects it replaced.",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": -60},
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"money": "-XS", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fair_high_striker",
                                "option": "swing_with_everything",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "A coconut falls! Of course it does: you're an Absolute Unit. It's yours.",
                    "failure": "Something goes ping in your Absolute Unit shoulder. Anyone who saw you ring that bell would be shocked.",
                },
            ],
        },
        {
            "label": "Study the angles",
            "description": "It's only physics.",
            "critical_success": "Off the pole, off the post, two coconuts. A small man in the crowd takes notes.",
            "success": "Your third ball finds the weak spot. One coconut, scientifically obtained.",
            "mild_success": "Your calculations are nearly right. You clip one.",
            "mild_failure": "While you're still calculating, the stall closes for tea.",
            "failure": "The maths was sound. The arm wasn't.",
            "critical_failure": "You explain your method loudly and then miss so badly that you hit the next stall.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
        },
        {
            "label": "Question the moss",
            "description": "Ask how long it's been there.",
            "critical_success": "The stallholder confesses everything about the glue, begs your silence and gives you a coconut.",
            "success": "You get a long history of the moss that avoids the question, and a free go.",
            "mild_success": "The stallholder says it's decorative. You let it lie.",
            "mild_failure": "He pretends not to hear you over the noisy engine.",
            "failure": "He announces that you're accusing him. The crowd sides with him.",
            "critical_failure": "The moss has been in his family for years. He cries and you have to comfort him all afternoon.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Juggle the balls first",
            "description": "Put on a show, then throw.",
            "critical_success": "Three balls in the air, three coconuts off their posts. The crowd fills your hat.",
            "success": "You flick one straight out of the juggle and a coconut drops. Applause.",
            "mild_success": "Lovely juggling. The throw was an afterthought.",
            "mild_failure": "The crowd enjoys the juggling and wanders off before you throw.",
            "failure": "You catch one on your nose.",
            "critical_failure": "All three go into the stallholder's tea.",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-XS"},
            "checks": {"fitness": 1},
            "effects": {"money": "-XS", "social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "conditions": {"experiences": ["juggling"]},
        },
        {
            "label": "Use the wrist",
            "description": "As painted on the stall.",
            "critical_success": "Every coconut comes down, moss and all. The stallholder pays you to stop.",
            "success": "One flick and a coconut drops. A queue forms to ask how.",
            "mild_success": "The coconut wobbles, thinks and falls.",
            "mild_failure": "The wrist works. The aim doesn't.",
            "failure": "You miss, and somebody asks for their money back from the other stall.",
            "critical_failure": "You flatten the stallholder's sign and pay for a new one.",
            "conditions": {
                "happened": [
                    {
                        "event": "fair_strongman_stall",
                        "option": "make_a_guest_appearance",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": -70},
        },
    ],
}
