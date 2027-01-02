# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pub_hi_vis_favour [pub_life/hi_vis_favour.py]: open_it_flat_to_share on a win (in 4 to 12 days)
# --- End of story links ---

# The Last Bag of Pickled Onion

EVENT = {
    "id": "pub_last_crisps",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Last Bag of Pickled Onion",
    "description": "One packet remains. You and a man in a bright yellow work jacket have asked for it at exactly the same moment.",
    "options": [
        {
            "label": "Arm wrestle for it",
            "description": "Settle it properly.",
            "critical_success": "You slam him down so fast the pub asks to see it again. The crisps have never tasted finer.",
            "success": "A long struggle, and the packet is yours.",
            "mild_success": "You win, but the crisps are crushed to dust.",
            "mild_failure": "You lose and are allowed to sniff the bag.",
            "failure": "Your wrist makes a noise like the crisps.",
            "critical_failure": "You go over the table, taking six drinks that you now owe for.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": -15},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_last_crisps",
                                "option": "arm_wrestle_for_it",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "It's the same man, and he's been doing wrist exercises. A longer struggle, and the packet is still yours.",
                    "failure": "It's the same man, and he's been doing wrist exercises. Your wrist makes a noise like the crisps.",
                },
            ],
        },
        {
            "label": "Open it flat to share",
            "conduct": "kind",
            "description": "Tear it down the seam.",
            "critical_success": "You part as sworn friends. He mends your fence that week for nothing.",
            "success": "A fair split and a pleasant chat.",
            "mild_success": "He takes the big ones.",
            "mild_failure": "The bag tears badly and crisps go everywhere.",
            "failure": "You both reach for the last one and bang heads.",
            "critical_failure": "He thinks you licked one first. Word spreads.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Offer to outbid him",
            "description": "Money talks.",
            "critical_success": "He's so amused he lets you have it and hands your coins back with more.",
            "success": "The barman takes your coins and you take the crisps.",
            "mild_success": "You get them, at a price that will be remembered.",
            "mild_failure": "He bids higher and you're both out of pocket.",
            "failure": "You've paid for them and he's eaten them.",
            "critical_failure": "They're soft. You paid a fortune for soft crisps.",
            "effects": {"money": "-XS", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
