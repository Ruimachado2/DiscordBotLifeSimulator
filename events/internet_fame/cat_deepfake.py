# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_net_cat_deepfake [internet_fame/after_net_cat_deepfake.py]: report_it_and_move_on on a loss (in 2 to 8 days)
#   after_net_cat_deepfake_well [internet_fame/after_net_cat_deepfake_well.py]: report_it_and_move_on on a win (in 2 to 8 days)
# --- End of story links ---

# The Cat With Your Face

EVENT = {
    "id": "net_cat_deepfake",
    "title": "The Cat With Your Face",
    "description": (
        "An account called @HumanCatOfficial has posted 400 videos of a cat "
        "with your face digitally stuck on it. The cat-you is knocking cups "
        "off tables, sitting in boxes and judging people.\n\n"
        "It has twice as many followers as the real you. Your own mum has liked every one."
    ),
    "options": [
        {
            "label": "Join in and act like a cat",
            "key": "embrace_it_and_act_like_a_cat",
            "description": "If you can't beat them, sit in a box.",
            "critical_success": "Your live video of knocking a mug off a table at the perfect moment trends for a week. You and the cat become the internet's favourite duo.",
            "success": "You post a video in a box. The internet goes wild. People talk about selling mugs and shirts.",
            "mild_success": "A few people find it funny. The cat still does it better.",
            "mild_failure": "Your boss sees you knocking cups off the office desk 'for content'. Awkward.",
            "failure": "You try to sleep in a box. It's too small. You're stuck. A child films you.",
            "critical_failure": "The real cat responds with a video of it doing your job better than you. Your boss watches it.",
            "performance_lost": {"critical_failure": "-M", "mild_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "The real cat responds with a video of it being you better than you are. Your mum watches it.",
                    "mild_failure": "Your nan sees you knocking cups off the table 'for content'. Awkward.",
                }
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "critical_success_sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Track down who's behind it",
            "description": "There's a person behind every cat.",
            "critical_success": "It's the cat. The cat runs it. The cat agrees to share the profits, 50-50. You've never had a business partner this fluffy.",
            "success": "It's your neighbour's teenage nephew. He agrees to take it down and gives you a cut of the ad money.",
            "mild_success": "You find the account owner, who apologises but keeps posting. At least they credit you now.",
            "mild_failure": "Your investigation leads you to a cat café. You spend all your money on lattes and find nothing.",
            "failure": "You find no more clues. The account posts a video of the cat-you laughing at you.",
            "critical_failure": "You accuse the wrong person, very publicly. They're a vicar. The cat posts about it.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"mild_failure": "-S"},
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Report it and move on",
            "description": "Fill in a form. Breathe.",
            "critical_success": "The account comes down, and with it every cat-face filter on the internet. You're quietly thanked by thousands.",
            "success": "Account removed. Peace. Your face is your own again.",
            "mild_success": "It's removed, but someone made a backup account: @HumanCatOfficial2.",
            "mild_failure": "The platform asks you to prove you're not a cat. You can't seem to.",
            "failure": "The report gets you banned instead. The cat stays.",
            "critical_failure": "The platform decides you're the impostor. You're now officially, legally, the cat.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Adopt a real cat and fight back",
            "description": "Put your own cat in a video. A real one.",
            "critical_success": "Your new cat is an instant star, doing much better than the fake one. You get a pet, a following and some peace.",
            "success": "You adopt a scruffy cat with a face like a disappointed judge. It is famous by Friday.",
            "mild_success": "You get a cat. It's not famous, but it does love you, in its way.",
            "mild_failure": "The cat refuses to be filmed. It sits under the bed all week judging you.",
            "failure": "The cat only does things off camera. On camera, it just stares at you.",
            "critical_failure": "The new cat joins forces with the fake cat. They make a video together. You're the villain.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "happiness": "+M", "social": "+S"},
            "sets": {"pets": "+1"},
            "failure_sets": {"pets": "+1"},
        },
    ],
}
