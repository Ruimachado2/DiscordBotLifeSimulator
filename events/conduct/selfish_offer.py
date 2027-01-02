# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_conduct_selfish_club [conduct/after_conduct_selfish_club.py]: pass_the_salt on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# People know what they're like (known_selfish, engine/conduct.py).

EVENT = {
    "id": "conduct_selfish_club",
    "weight": 2,
    "once": True,
    "conditions": {"flags": ["known_selfish"]},
    "title": "The Number One Club",
    "description": "A gold envelope. You've been noticed. **The Number One Club** meets on the first of the month, and everybody in it looks after exactly one person. There's a dinner. Everyone brings their own, and nobody shares. They'd like you to be the chairperson.",
    "options": [
        {
            "label": "Be the chairperson",
            "key": "be_the_chair",
            "description": "You get the big chair.",
            "conduct": "selfish",
            "critical_success": "You're magnificent. You spend the club's money on a bigger chair, and they rise as one to applaud. It's just what they'd have done.",
            "success": "You run a very strict dinner. No one passes the salt. You go home with the members' money in your pocket, as is traditional.",
            "mild_success": "You become chairperson, but you have to bring your own chair.",
            "mild_failure": "All nine of them are also the chairperson. The meeting ends when there are no chairs left.",
            "failure": "They vote you out before the soup, one vote each, for themselves.",
            "critical_failure": "They let you sit down, then charge you for the chair, the table, the candle and the view of the candle.",
            "checks": {"social": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"happiness": "-M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Pass the salt",
            "description": "Just to see what happens.",
            "conduct": "kind",
            "critical_success": "There's a terrible hush. Then an old man takes it, and says 'thank you', and it's the first time he's ever said it. By ten they're all sharing a trifle. The club's never the same again, and it writes to you every Christmas.",
            "success": "Someone takes it. Someone else passes the pepper. It spreads down the table like a yawn.",
            "mild_success": "They take the salt, and they keep it. But one of them winks.",
            "mild_failure": "They vote to make it against the rules. The vote is nine to one.",
            "failure": "You're asked to leave, and to leave the salt.",
            "critical_failure": "They think it's an attack. The candles go out. When they come on again, your dinner's gone and so is your coat.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": 20, "happiness": "-S"},
        },
        {
            "label": "Send the envelope back empty",
            "description": "But keep the gold bit.",
            "conduct": "selfish",
            "critical_success": "The gold's real. The club's so impressed that it makes you a member for life and asks nothing of you, ever.",
            "success": "You peel the gold off with a butter knife. It's worth a nice bit of money.",
            "mild_success": "It's gold paint, but the envelope's useful.",
            "mild_failure": "They send you a bill for the envelope. It's in a gold envelope.",
            "failure": "They've put you down as 'one of us'. You catch yourself in the hall mirror, holding a butter knife.",
            "critical_failure": "They frame it. It's on the wall now, with your name on it, under 'INSPIRATION'.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
    ],
}
