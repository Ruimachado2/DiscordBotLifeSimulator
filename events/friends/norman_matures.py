# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_haunted_sleepover [friends/haunted_sleepover.py]: let_norman_talk on a win (in 10 to 25 days)
# --- End of story links ---

# Follows letting the accountant ghost talk (friend_haunted_sleepover).

EVENT = {
    "id": "friend_norman_matures",
    "title": "Norman's Money Has Grown",
    "once": True,
    "stages": ["teen", "young_adult", "adult"],
    "description": "A brown envelope arrives, posted in 1974. Norman, the ghost from the sleepover, gave you some very sensible money advice. It turns out he also opened a savings account for you while you weren't looking, and the money is now ready.",
    "after": {
        "event": "friend_haunted_sleepover",
        "option": "let_norman_talk",
        "outcome": "win",
        "in_days": [10, 25],
    },
    "options": [
        {
            "label": "Cash it in",
            "description": "Money is money, even spooky money.",
            "critical_success": "Money that has been earning extra since 1974 is a wonderful thing. The cashier has to fetch a manager and a chair.",
            "success": "A tidy sum, paid partly in old pound notes. The bank accepts most of them.",
            "mild_success": "A small, pleasing amount. Enough for a takeaway and a moment's gratitude.",
            "mild_failure": "There's a charge for taking it out early. Norman did say.",
            "failure": "The bank says the account holder is deceased, and means you. It takes all week.",
            "critical_failure": "The account owes forty years of charges. A man in a grey suit comes round.",
            "effects": {"money": "+L"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": -230},
        },
        {
            "label": "Get the ghost board out and thank him",
            "key": "get_the_spirit_board_out_and_thank_him",
            "description": "It's only polite.",
            "critical_success": "Norman is so touched that somebody has finally thanked him that he glows, and goes to his rest with a small wave and a tip about savings.",
            "success": "Norman spells out 'YOU ARE WELCOME', then 'KEEP YOUR RECEIPTS'. A lovely moment.",
            "mild_success": "Norman is in a meeting, but leaves a message.",
            "mild_failure": "You get somebody else's accountant. He is less warm.",
            "failure": "Norman arrives with a three-hour update on tax allowances.",
            "critical_failure": "You summon an auditor. A very dead, very thorough auditor.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Leave it to grow",
            "description": "He'd want you to be patient.",
            "critical_success": "Somewhere, a ghost weeps with pride. You feel unusually sensible for weeks, and some extra money turns up.",
            "success": "You file the envelope neatly. It's the most adult thing you've done.",
            "mild_success": "You leave it on the side, under a mug. That counts.",
            "mild_failure": "You fret about it at night, which rather spoils the point.",
            "failure": "You lose the envelope. Something sighs in the wardrobe.",
            "critical_failure": "A ghost goose eats the envelope and you spend days filling in forms.",
            "money_gained": {"critical_success": "+S"},
            "effects": {"intelligence": "+M"},
            "checks": {"stress": -1},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
