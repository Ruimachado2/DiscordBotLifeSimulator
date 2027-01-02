# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_long_con_offer [long_con/after_long_con_offer.py]: say_no_thank_you on a win (in 2 to 8 days)
#   long_con_second_offer [long_con/second_offer.py]: lend_him_a_tenner, ask_him_about_the_hat (in 4 days)
# --- End of story links ---

# The charming stranger, part one. Whether he's honest is the life's hidden
# answer (engine/data/town_stories.py), and {con_sign_1} is a true sign of it.

EVENT = {
    "id": "long_con_offer",
    "title": "A Man with a Very Good Hat",
    "description": "A man sits down at your table in the café. His name is Mr Sterling, his hat is magnificent and he has never met anybody quite like you. He buys warm chairs, he says, and sells them to people who are cold. It can't go wrong. He'd let you join in for ten pounds.\n\n{con_sign_1}",
    "once": True,
    "weight": 6,
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"money": {"min": 20}},
    "options": [
        {
            "label": "Lend him ten pounds",
            "key": "lend_him_a_tenner",
            "description": "It's only ten pounds. Watch what he does.",
            "critical_success": "He's back by Friday with your ten pounds, two more and a chair. It's still warm.",
            "success": "He's back by Friday with your ten pounds and another one to keep it company.",
            "mild_success": "He's back on Saturday, out of breath, with your ten pounds and a bit over.",
            "mild_failure": "He's back on Monday with exactly your ten pounds. 'Cold week,' he says.",
            "failure": "It takes him nine days and a long story, but your money comes home.",
            "critical_failure": "Your ten pounds comes back by post, in coins, one at a time. You've paid the postage.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-XS"},
            "followup": {"event": "long_con_second_offer", "in_days": 4},
            "failure_followup": {"event": "long_con_second_offer", "in_days": 4},
        },
        {
            "label": "Ask him about the hat",
            "description": "See if he likes talking about anything but money.",
            "critical_success": "He lets you try it on. You see what he means about everything.",
            "success": "It was his father's, he says, and there's a long story with a horse. You tell him one back. He'll see you again.",
            "mild_success": "He tells you half of it, and leaves you wanting the other half. He'll be back.",
            "mild_failure": "He says you can't rush a hat. He'll tell you next time.",
            "failure": "He puts it on you. It's too big, and you walk into the cake stand. He says you'll laugh about it next week.",
            "critical_failure": "You sit on it. He goes very quiet, and says he'll be back when it's better.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "followup": {"event": "long_con_second_offer", "in_days": 4},
            "failure_followup": {"event": "long_con_second_offer", "in_days": 4},
        },
        {
            "label": "Say no thank you",
            "description": "You're not cold, and you've got chairs.",
            "critical_success": "He tips the magnificent hat. 'Somebody taught you well,' he says, and pays for your tea.",
            "success": "He bows, wishes you luck and moves on to the next table.",
            "mild_success": "He asks if you're sure, and you're sure, and that's that.",
            "mild_failure": "He asks if you're sure eleven times.",
            "failure": "He leaves, and you've got his bill.",
            "critical_failure": "He leaves, and somehow you've got his bill, his umbrella and a chair to look after.",
            "effects": {"stress": "-S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-XS"},
        },
        {
            "label": "Try to sell him your chair",
            "description": "It's warm. You're on it.",
            "critical_success": "He pays much more than it's worth, on the spot, and shakes your hand with both of his. It's the café's chair.",
            "success": "He laughs until he has to take off the hat, and buys you a bun.",
            "mild_success": "He looks at the chair for a long time. 'Lukewarm,' he says, but he smiles.",
            "mild_failure": "He turns it upside down and finds the café's name on it.",
            "failure": "The café finds out, and you finish your tea standing up.",
            "critical_failure": "He buys it, and the café wants it back, and you're the only one still there.",
            "difficulty": "hard",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
