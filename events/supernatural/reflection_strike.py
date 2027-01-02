# Your Reflection Goes on Strike

EVENT = {
    "id": "super_reflection_strike",
    "stages": ["teen", "young_adult"],
    # A vampire has no reflection to argue with.
    "conditions": {"form": ["human", "werewolf", "zombie"]},
    "title": "Your Reflection Goes on Strike",
    "description": "You look in the mirror and your reflection doesn't move. It folds its arms. It holds up a little sign: \"NO MORE COPYING WITHOUT FAIR PAY.\"\n\nApparently it's been doing this for free for years, and it's had enough. It wants a union.",
    "options": [
        {
            "label": "Negotiate",
            "description": "Everybody has a price.",
            "critical_success": "You agree a fair deal: it copies you, you moisturise more. Your skin has never looked better, on either side of the glass.",
            "success": "It accepts two biscuits a week and a day off on Sundays. You don't use mirrors on Sundays now. It's fine.",
            "mild_success": "It agrees to copy you, but only from the waist up. Getting dressed takes longer.",
            "mild_failure": "It wants a pension. You agree. You don't know how you'll pay a mirror a pension.",
            "failure": "Talks break down. It now copies the neighbour instead.",
            "critical_failure": "It brings in the other mirrors. Every reflective surface in your house is on strike, including the kettle.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} sits in as your advisor. Two biscuits a week and Sundays off, signed on the bathroom glass.",
                    "failure": "Talks break down. It now copies {friend}, and does them better than you do.",
                    "critical_failure": "Your reflection asks {friend} to be ITS friend instead. {friend} says they'll think about it.",
                }
            ],
        },
        {
            "label": "Let it take your place",
            "description": "You could do with a day off yourself.",
            "critical_success": "Your reflection goes out in your place and comes back with all your jobs done and three new friends. You'll take it.",
            "success": 'It does your day perfectly. Nobody notices, except the woman in the corner shop, who says you look "backwards, somehow".',
            "mild_success": "It does an okay job, but parts its hair on the wrong side. Everyone asks if you're all right.",
            "mild_failure": "It does the day wrong in every possible way, but backwards. You get the blame.",
            "failure": "It refuses to come back. You spend the week living in the mirror, copying it.",
            "critical_failure": "It takes your place for good and you're stuck in the bathroom mirror, waving at strangers.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "intelligence": "+S"},
        },
        {
            "label": "Cover all the mirrors",
            "description": "No reflection, no strike.",
            "critical_success": "You cover the mirrors and discover you look great without checking. Your confidence soars.",
            "success": "No mirrors, no problem. You just get dressed by feel.",
            "mild_success": "You go out with your jumper on inside out, but nobody minds much.",
            "mild_failure": "You go out with toothpaste on your face. Everyone minds.",
            "failure": "Your reflection shows up in shop windows instead, holding the sign higher.",
            "critical_failure": "Your reflection starts appearing in puddles, spoons and other people's sunglasses, giving you a thumbs down.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Join the strike",
            "description": "Solidarity with your other self.",
            "critical_success": "You and your reflection march together. The local news covers it. You're both very photogenic.",
            "success": "You stand side by side holding signs. It's oddly bonding. You understand yourself better.",
            "mild_success": "You strike too, but from what? It's a bit confusing for everyone.",
            "mild_failure": "You go on strike from everything else too. That goes about as well as you'd expect.",
            "failure": "Your reflection says joining this late makes you a traitor. Even it doesn't like you now.",
            "critical_failure": "The strike spreads to your shadow. You spend a week with no reflection and no shadow, and people start calling a priest.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
    ],
}
