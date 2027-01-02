# The Apostrophe Crusade

EVENT = {
    "id": "net_apostrophe_crusade",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Apostrophe Crusade",
    "description": (
        "The greengrocer's board says 'Banana's, 50p'. You photographed it with a sigh and posted it "
        "with the words 'Please. Just once.'\n\n"
        "The photo has gone round the country. Grammar fans are cheering, the greengrocer is hurt, "
        "and a man named Nigel has replied 'actually, you should have used a colon'."
    ),
    "options": [
        {
            "label": "Apologise to the greengrocer",
            "conduct": "honest",
            "description": "Buy a banana and say sorry.",
            "critical_success": "The greengrocer hugs you and offers a lifetime supply of bananas, which she writes down on the board with a perfect apostrophe.",
            "success": "She accepts, you buy a bunch and she fixes the sign herself. It becomes a minor local landmark.",
            "mild_success": "She takes the apology but you can tell she is still wounded. The bananas are great.",
            "mild_failure": "She nods stiffly and charges you full price. The bananas are a bit green.",
            "failure": "She tells you the apostrophe was a family heirloom and refuses to serve you.",
            "critical_failure": "The greengrocer puts your picture up behind the till with the words 'NO APOSTROPHES FOR THIS ONE'.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"mild_failure": "-XS", "success": "-XS"},
        },
        {
            "label": "Stick to your point",
            "key": "double_down",
            "description": "Language matters.",
            "critical_success": "A national dictionary invites you to talk about punctuation and you leave the stage with a standing ovation.",
            "success": "You write some exciting posts. The grammar crowd crowns you their champion.",
            "mild_success": "A few hundred people agree with you, and a few hundred more explain that you are wrong.",
            "mild_failure": "You spell one word wrongly in your thread and are stuck in it for days.",
            "failure": "Your own post has a typo, which goes round faster than the original.",
            "critical_failure": "You use an apostrophe wrongly in your last post and it is posted on a screen above the high street.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+L", "stress": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Take the post down",
            "description": "That was a bad idea.",
            "critical_success": "The post goes and everyone moves on to a story about a duck. You sleep very well.",
            "success": "It vanishes and your life goes back to normal. The greengrocer never finds out.",
            "mild_success": "Someone has already screenshotted it, but the screenshot is blurry.",
            "mild_failure": "It's gone, but several people ask why you deleted it. You say 'reasons'.",
            "failure": "The screenshots are everywhere and one has your name on it in red circles.",
            "critical_failure": "Deleting it makes the news. 'Grammar Hero Gives Up' is a headline.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Start selling stickers",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "net_pun_review_bakery"}]},
                    "success": "The baker puts your stickers by the till, because you're a good rival at puns. Your little business is born.",
                    "failure": "The printer misses an apostrophe. The baker replies with a pun about it, and Nigel is delighted.",
                }
            ],
            "description": "Fix apostrophes, for a small fee.",
            "critical_success": "Your sticker 'Apostrophe Rescue Kit' becomes a surprise hit. Shops order them by the hundred.",
            "success": "A few shops buy a pack of your stickers and your little business is born.",
            "mild_success": "You sell about twenty, mostly to a retired teacher and her friends.",
            "mild_failure": "The stickers are the wrong way up and every apostrophe looks like a comma.",
            "failure": "The printer misses an apostrophe in the sticker's own slogan. Nigel is delighted.",
            "critical_failure": "The stickers arrive spelled 'Apostrophe Resuce' and you have to pay for five hundred.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"money": "-M"},
            "money_lost": {"critical_failure": -130},
        },
    ],
}
