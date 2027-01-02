# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   spider_beige_rematch [mutant_spider/beige_rematch.py]: any option (in 6 days)
# --- End of story links ---

# The Beige Menace
# A supervillain wants you on his team. He comes back either way
# (spider_beige_rematch).

EVENT = {
    "id": "spider_villain_pitch",
    "conditions": {"flags": ["spider_powers"]},
    "once": True,
    "followup": {"event": "spider_beige_rematch", "in_days": 6},
    "title": "The Beige Man",
    "description": (
        "A man in a beige suit, beige cape and beige mask is waiting on "
        "your doorstep. He has a beige briefcase. He calls himself the "
        "Beige Menace.\n\n"
        "'I've seen your work,' he says. 'Sticky. Agile. Underpaid. Join "
        "me, and together we shall make the whole town beige.'"
    ),
    "options": [
        {
            "label": "Turn him down flat",
            "description": "No. Absolutely not. You like colour.",
            "critical_success": "Your refusal is so heroic that he weeps beige tears and leaves. A passer-by applauds. You feel ten feet tall.",
            "success": "'Very well,' he hisses. 'You'll regret this.' He walks off, very slowly, to a beige car.",
            "mild_success": "He leaves, but first he pushes a beige leaflet through every door in the street.",
            "mild_failure": "He takes it badly and paints your front door beige before he goes. It's a nice beige. You hate it.",
            "failure": "He takes it very badly. Your gate, your bins and your gnome are all beige by morning.",
            "critical_failure": "He zaps you with his Beige Ray. You're beige for a week. Nobody can see you against the walls at work.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "He zaps you with his Beige Ray. You're beige for a week. Nobody can see you against the walls at home.",
                }
            ],
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "+S"},
            "failure_effects": {"happiness": "-M"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Fight him at the gas works",
            "key": "fight_him_on_the_gasworks",
            "description": "End this now, before the beige spreads.",
            "critical_success": "You web him to the top of the giant gas tank, but he slips out of his cape and runs, shouting that he'll be back. The crowd cheers you anyway.",
            "success": "A dramatic fight across the gasworks. He flees, his cape torn, swearing revenge.",
            "mild_success": "You win, just about, but he knocks you into a puddle of something oily. You smell of gas for days.",
            "mild_failure": "He hits you with his Beige Ray and you fall from the walkway. You land in a heap of pipes and he escapes laughing.",
            "failure": "You're thrown off the gas tank and land on a builders' cabin. He leaves you a get-well card. It's beige.",
            "critical_failure": "The fight breaks a gas pipe. You're blown across the canal and into an amateur football match.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "health": "-S"},
            "failure_effects": {"health": -30},
            "deadly": "Fell off a gasometer fighting a man dressed entirely in beige",
        },
        {
            "label": "Join him, just for the dental plan",
            "description": "Villainy has excellent benefits.",
            "critical_success": "The Beige Menace makes you his second in command, with a company car. You quietly spend the pay on a children's hospital.",
            "success": "The money is good and the work is mostly painting things, and it turns into a steady job. You feel only a little guilty.",
            "mild_success": "You get paid, but the uniform is itchy and the meetings go on for hours.",
            "mild_failure": "Your first job is to paint a library beige. You can't do it. He takes money off your pay.",
            "failure": "The Menace fires you on day one for wearing a red sock. You keep the guilt and none of the money.",
            "critical_failure": "On your first robbery the police catch you, alone, holding a paint roller. The Menace has disappeared into a beige wall.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+L", "stress": "+M"},
            "failure_effects": {"social": "-M", "money": "-S"},
            "sets": {"flags": ["has_job"], "income": "+2"},
        },
        {
            "label": "Offer him a cup of tea and a chat",
            "description": "Maybe he just needs a friend.",
            "critical_success": "Over three cups of tea he admits he only wanted to be noticed. He says he'll try watercolours. He doesn't sound sure.",
            "success": "He has a good cry about his childhood. He promises to think about some new colours.",
            "mild_success": "He enjoys the tea but asks for it to be less brown. He still plans to beige the town, but more politely.",
            "mild_failure": "He drinks the tea, takes the biscuits and paints your mug beige on the way out.",
            "failure": "He takes the tea as a sign of weakness. He laughs for a full minute and leaves without washing up.",
            "critical_failure": "He beiges your kitchen while the kettle boils. You don't notice until you try to find the fridge.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "spider_costume_nan",
                                "option": "let_nan_knit_the_costume",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Nan pops round with her needles and offers to knit him something with a bit of colour in. He has a good cry and agrees to mustard.",
                    "failure": "He spots nan's knitted suit on the radiator, laughs for a full minute and leaves without washing up.",
                }
            ],
        },
    ],
}
