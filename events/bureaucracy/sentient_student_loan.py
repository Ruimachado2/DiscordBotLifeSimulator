# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   admin_clive_settles_down [bureaucracy/clive_settles_down.py]: make_friends_with_clive on a win (in 10 to 20 days), if its conditions hold
# --- End of story links ---

# Your Student Loan Has Moved In

EVENT = {
    "id": "admin_sentient_student_loan",
    "once": True,
    "title": "Your Student Loan Has Moved In",
    "description": (
        "Your student loan statement arrives, unfolds itself on the "
        "kitchen table and introduces itself as Clive.\n\n"
        "Clive has grown so large with interest that he's become "
        "self-aware. He has brought a suitcase. He intends to follow you "
        "around 'until we're square', which by his own maths is never."
    ),
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "options": [
        {
            "label": "Pay Clive off a bit",
            "description": "Feed him some coins. He likes coins.",
            "critical_success": "Clive is so pleased that he shrinks to the size of a postage stamp and goes to live in your wallet, quietly.",
            "success": "Clive purrs, shrinks a bit and agrees to sleep in the drawer instead of your bed.",
            "mild_success": "He shrinks slightly, though he immediately grows back by a tiny bit of interest.",
            "mild_failure": "He eats the coins, then asks about late fees. There are late fees.",
            "failure": "The payment goes on his 'admin charge'. He's actually bigger now, and very pleased with himself.",
            "critical_failure": "He sees your bank balance, laughs, and moves his whole family in: an overdraft and two credit cards.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "stress": "-L"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Make friends with Clive",
            "description": "If he's here for decades, you might as well get along.",
            "critical_success": "Clive turns out to be brilliant company. He's great at quizzes and has an amazing memory for numbers. You win the pub quiz every week.",
            "success": "Clive turns out to be good company. He helps with your coursework, at a small fee.",
            "mild_success": "You get along all right, though he insists on adding interest to the washing-up rota.",
            "mild_failure": "Clive is a terrible lodger. He leaves paperwork everywhere.",
            "failure": "He tells all your friends exactly how much you owe. In detail. At your birthday party.",
            "critical_failure": "Clive gets a girlfriend, a mortgage statement called Sandra. They're very loud.",
            "checks": {"social": 1},
            "money_lost": {"success": "-XS"},
            "effects": {"social": "+M", "happiness": "+M"},
            "sets": {"flags": ["clive_friend"]},
        },
        {
            "label": "Feed him to the shredder",
            "description": "There's no going back.",
            "critical_success": "Clive is shredded into confetti. The loan company loses all your records and sends a letter saying 'never mind'.",
            "success": "Clive goes through the shredder screaming. You use the strips for a neighbour's hamster bedding.",
            "mild_success": "He's shredded, but reassembles himself at night, slightly taped together.",
            "mild_failure": "Clive jams the shredder and threatens legal action through a mouthful of paper.",
            "failure": "The loan company sends Clive's big brother, Clive Senior, who has debt collectors.",
            "critical_failure": "Clive is shredded and every strip becomes a tiny new Clive. There are hundreds of them now.",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_effects": {"stress": 25},
        },
        {
            "label": "Ignore him completely",
            "conduct": "selfish",
            "description": "Out of sight, out of mind.",
            "critical_success": "Clive gets bored and leaves to bother a millionaire instead. You hear he's very happy there.",
            "success": "Clive sulks in the corner. You get on with your life.",
            "mild_success": "He mostly stays quiet, apart from the odd cough when you buy a coffee.",
            "mild_failure": "He follows you into the shower. He's soggy now, and furious.",
            "failure": "He writes to your parents. Then your university. Then your favourite band.",
            "critical_failure": "He gets into your phone and sets your ringtone to a recording of interest being added.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
    ],
}
