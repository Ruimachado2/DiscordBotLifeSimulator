# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   super_jogger_fun_run [supernatural/jogger_fun_run.py]: offer_to_find_his_head on a win (in 5 to 15 days)
# --- End of story links ---

# The Headless Jogger

EVENT = {
    "id": "super_headless_jogger",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {
        "not_happened": [
            {
                "event": "super_headless_jogger",
                "option": "offer_to_find_his_head",
                "outcome": "win",
            }
        ]
    },
    "title": "The Headless Jogger",
    "description": "Every morning on your run, a jogger overtakes you. He's in very nice running gear, he has an excellent stride, and he has no head.\n\nToday he slows down beside you, jogging on the spot. Somewhere, you're not sure where, a voice says: \"Race you to the quarry.\"",
    "options": [
        {
            "label": "Race him to the quarry",
            "description": "He can't even see where he's going.",
            "critical_success": "You win by a nose. He hasn't got one, so it's yours. He shakes your hand and gives you his spare trainers.",
            "success": "You beat him. He takes it well, for someone without a face to show it.",
            "mild_success": "You only just lose, but your time is the best of your life.",
            "mild_failure": "He wins easily. You pull something in your leg trying to keep up.",
            "failure": "You run so hard you go straight past the finish and down the quarry slope.",
            "critical_failure": "You beat him to the edge of the quarry. He stops. You don't.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+L", "happiness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Lost a race to a man with no head",
        },
        {
            "label": "Offer to find his head",
            "description": "It must be somewhere.",
            "critical_success": "You find it in the lost property at the leisure centre. He's overjoyed. His head is quite handsome, actually.",
            "success": "You find it in a hedge. It's very grateful and recommends a good physio.",
            "mild_success": "You find a head. It's not his, but he says it'll do for now.",
            "mild_failure": "You find his hat. He's polite about it, but it's clearly not the same.",
            "failure": "You spend all week looking in hedges and find nothing except a very cross hedgehog.",
            "critical_failure": "You find the head. It does not want to go back. It wants to come home with you.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Join his running club",
            "description": "Very small, very spooky.",
            "critical_success": "The club is brilliant: three headless joggers, a ghost and a lady from the bakery. You've never been so fit.",
            "success": "The club runs at dawn and never stops for breath, because most of them don't need it. You get much fitter.",
            "mild_success": "The club is fine, but the post-run chat is mostly about missing heads.",
            "mild_failure": "They run through walls. You do not. Your nose has a bruise.",
            "failure": "Their warm-down is a jog through the cemetery at midnight. You don't sleep for days.",
            "critical_failure": "You join, and are voted club treasurer. Nobody has paid their membership fee since 1897.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"fitness": "+M", "social": "+M"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["ran_a_10k"]},
                    "success": "You've done ten kilometres for a medal, so they put you up front. You've never run so happily.",
                    "critical_success": "You out-run the lot of them. They vote you captain, on a show of hands and one show of neck.",
                    "failure": "Even with your 10K medal you can't keep up with people who don't need to breathe.",
                }
            ],
        },
        {
            "label": "Take a different route",
            "description": "There are other parks.",
            "critical_success": "Your new route goes past a bakery that gives runners free buns. You should have done this years ago.",
            "success": "The new route is quiet, pleasant and contains no headless people.",
            "mild_success": "The new route is fine, but there's a hill. A big hill.",
            "mild_failure": "The new route has a goose on it. The goose is worse than the jogger.",
            "failure": "The headless jogger takes the new route too. Now he waves. You think he waves.",
            "critical_failure": "Every route you try, he's already on it, stretching. He's been waiting.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "fitness": "+S"},
        },
    ],
}
