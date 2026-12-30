# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_summer_job [work/after_summer_job.py]: enjoy_your_summer on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Your First Summer Job

EVENT = {
    "id": "summer_job",
    "stages": ["teen", "young_adult"],
    "conditions": {"flags": ["-has_job"]},
    "title": "Your First Summer Job",
    "description": (
        "Summer is approaching. The family group chat suggests getting a "
        "summer job to earn some money. You have several options."
    ),
    "options": [
        {
            "label": "Work at a restaurant",
            "description": "A busy job, but decent money.",
            "critical_success": "You're the best server the restaurant has ever had. The tips are huge and the chef names a pudding after you.",
            "success": "Your hard work impresses the manager. You earn good money!",
            "mild_success": "You earn decent money, but the tips are mostly small coins and one very old mint.",
            "mild_failure": "You drop a tray on day two and spend the rest of summer washing up. Your fingers are wrinkly until October.",
            "failure": "The job is exhausting and your manager is difficult.",
            "critical_failure": "You serve soup to the wrong table, the table is a food critic, and the review is about you personally. One star. For the chair.",
            "checks": {"social": 1, "health": 1},
            "effects": {"money": "+M", "social": "+XS", "stress": "+S"},
        },
        {
            "label": "Work at a supermarket",
            "description": "A stable and predictable job.",
            "critical_success": "You're Employee of the Month three months running. You save loads and know every barcode in the shop by heart.",
            "success": "You become a reliable employee and save some money.",
            "mild_success": "You save a little, but spend most of it on the reduced doughnuts at the end of every shift.",
            "mild_failure": "You spend the summer stacking tins of beans. It's quiet, the pay is low and you dream about beans every night.",
            "failure": "The long shifts leave you exhausted.",
            "critical_failure": "You get locked in the freezer aisle for an afternoon on your first week. The rest of your summer is mostly spent thawing.",
            "checks": {"health": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "+XS"},
        },
        {
            "label": "Start a small business",
            "description": "Take a risk and try something yourself.",
            "critical_success": "Your little stall becomes a summer empire. By August you have staff, a logo and a very confused accountant.",
            "success": "Your little business becomes surprisingly popular!",
            "mild_success": "You make a profit, just about. Most of it comes from your neighbours, who buy out of pity.",
            "mild_failure": "You almost break even, then rain ruins your stock. You lose a bit, but you learn a lot, mostly about rain.",
            "failure": "You lose some of your savings trying to make it work.",
            "critical_failure": "The council shuts your stall down for 'unlicensed fun'. You lose your stock, your savings and your folding table.",
            "conditions": {"money": {"min": 20}},
            "checks": {"intelligence": 1, "money": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "intelligence": "+S", "stress": "+M"},
            "failure_effects": {"money": "-M", "stress": "+S"},
            "standing": {"critical_failure": {"council": "-1"}},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "school_tuck_shop_bank"}]},
                    "success": "Everything you learned at the Playground Bank applies. Your little business booms, without a single pastille.",
                    "mild_success": "It does well, though your first customer tries to pay in sherbet.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_tuck_shop_bank",
                                "option": "invest_in_sherbet",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "failure": "You trust a rumour and buy too much stock, just like the sherbet days.",
                },
            ],
        },
        {
            "label": "Enjoy your summer",
            "description": "Forget working. It's time to relax.",
            "critical_success": "You have the best summer anyone has ever had: festivals, beaches, a sunset that makes you cry. You'll still talk about it at ninety.",
            "success": "You have the summer of your life!",
            "mild_success": "You have a lovely summer, but rain cancels half your plans. You get very good at board games.",
            "mild_failure": "You spend most of the summer deciding what to do. By the time you decide, it's September.",
            "failure": "Summer flies by and you regret not earning anything.",
            "critical_failure": "You spend the whole summer on the sofa watching other people's holiday photos online. Then the sofa breaks.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "money": "-XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Busk as Grievous Toast",
            "description": "The band needs money. So do you.",
            "critical_success": "A passing festival organiser books you on the spot. The hat fills twice.",
            "success": "A good summer on the high street. People pay, some to listen and some to stop.",
            "mild_success": "You make enough for new strings and a bag of chips.",
            "mild_failure": "Somebody drops a button in the hat and takes change.",
            "failure": "The bassist takes the hat home and is never clear about what was in it.",
            "critical_failure": "The council measures you as a minor earthquake and confiscates the amplifier.",
            "conditions": {
                "not_happened": [{"event": "rebel_garage_band", "option": "cancel_the_gig"}],
                "happened": [{"event": "rebel_garage_band"}],
            },
            "checks": {"social": 1},
            "effects": {"money": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
    ],
}
