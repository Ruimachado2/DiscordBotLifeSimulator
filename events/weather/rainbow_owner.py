# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wx_rainbow_end [weather/rainbow_end.py]: climb_into_the_skip on a win (in 3 to 10 days)
# May book:
#   wx_teaspoon_man [weather/teaspoon_man.py]: offer_him_a_swap on a win (in 4 to 12 days)
# --- End of story links ---

# A Small Man in Green

EVENT = {
    "id": "wx_rainbow_owner",
    "after": {
        "event": "wx_rainbow_end",
        "option": "climb_into_the_skip",
        "outcome": "win",
        "in_days": [3, 10],
    },
    "once": True,
    "title": "A Small Man in Green",
    "description": "A very small man in a green waistcoat is standing on your doorstep, tapping one foot. He says you took something out of his skip behind the bus depot. He says it with great precision, down to the smell.",
    "options": [
        {
            "label": "Give it back",
            "conduct": "honest",
            "description": "You found it, but it isn't yours.",
            "critical_success": "He is so astonished by honesty that he leaves you a far bigger pouch than the one you took from.",
            "success": "He takes it, counts, and tips you for your manners.",
            "mild_success": "He takes it and says 'Hmph' in a nearly warm way.",
            "mild_failure": "He says there was more. There wasn't.",
            "failure": "He takes it, then charges you for borrowing it.",
            "critical_failure": "He takes it, your left shoe and the doormat.",
            "effects": {"stress": "-M", "money": "+XS"},
            "difficulty": "easy",
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Offer him a swap",
            "description": "Have you seen this lovely teaspoon?",
            "critical_success": "He weeps over the teaspoon and throws in three gold coins to be fair.",
            "success": "A trade is struck. You come out well ahead.",
            "mild_success": "He takes the teaspoon and half your sandwich.",
            "mild_failure": "He is insulted by the teaspoon.",
            "failure": "He swaps you a button and somehow walks off with your purse money.",
            "critical_failure": "In the swap, he gives you a real curse on your toast.",
            "effects": {"intelligence": "+S", "money": "+S"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Say you've never seen a skip",
            "description": "Ever. In your life.",
            "critical_success": "He admires the lie so much that he shakes your hand and calls you one of the family.",
            "success": "He stares, sniffs and goes to bother someone else.",
            "mild_success": "He goes, but leaves a very small ladder by your window.",
            "mild_failure": "He sits on your step until dark.",
            "failure": "You still smell of the skip. He follows the smell.",
            "critical_failure": "Every coin you own turns to chocolate overnight, and soft chocolate at that.",
            "critical_failure_effects": {"money": "=0"},
            "effects": {"happiness": "+M"},
            "difficulty": "hard",
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
