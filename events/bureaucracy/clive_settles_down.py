# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_sentient_student_loan [bureaucracy/sentient_student_loan.py]: make_friends_with_clive on a win (in 10 to 20 days)
# --- End of story links ---

# Follows making friends with the sentient student loan: Clive has news.

EVENT = {
    "id": "admin_clive_settles_down",
    "title": "Clive Has Met Someone",
    "description": "Clive, your student loan, clears his throat on the kitchen table. He's met a very nice mortgage. They're getting married, he would like you to be best man, and frankly he's been meaning to talk about what happens to the balance.",
    "stages": ["young_adult", "adult"],
    "once": True,
    "conditions": {"flags": ["clive_friend"]},
    "after": {
        "event": "admin_sentient_student_loan",
        "option": "make_friends_with_clive",
        "outcome": "win",
        "in_days": [10, 20],
    },
    "options": [
        {
            "label": "Give the speech of your life",
            "description": "Mention the maths homework.",
            "critical_success": "There isn't a dry statement in the room. As a wedding favour, Clive knocks a huge lump off himself and posts you the difference.",
            "success": "The speech goes down beautifully. Clive is so touched he waives a month of interest and slips you something for your trouble.",
            "mild_success": "A decent speech. Clive laughs in the right places, mostly.",
            "mild_failure": "You mention his old balance. The mortgage didn't know.",
            "failure": "You read out the interest rate as a joke. Nobody laughs. Lawyers take notes.",
            "critical_failure": "You lose the ring down a drain and pay for another out of your own pocket.",
            "effects": {"money": "+M", "social": "+M"},
            "failure_effects": {"social": "-M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Ask him to write you off as a wedding present",
            "description": "He's in a generous mood.",
            "critical_success": "Clive is so happy that he forgives the lot and returns your last few payments 'with love'.",
            "success": "He thinks about it over a slice of cake, then agrees to forget a very decent chunk.",
            "mild_success": "He'll forget the late fees. You'll take it.",
            "mild_failure": "The mortgage overhears and has a word with him. The answer is no.",
            "failure": "He's deeply hurt that you'd bring money into it. He is money.",
            "critical_failure": "He is so offended that he doubles the admin charge on the spot.",
            "effects": {"money": "+L"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "difficulty": "hard",
        },
        {
            "label": "Help with the seating plan",
            "conduct": "kind",
            "description": "Keep the credit cards away from the overdraft.",
            "critical_success": "Your seating plan prevents at least one repossession. Both families adore you.",
            "success": "Everybody sits where they should. Clive hugs you, papery and warm.",
            "mild_success": "Only one argument, between two store cards.",
            "mild_failure": "You seat an overdraft next to the bar. It gets much bigger.",
            "failure": "You seat Clive Senior with the bride's family. He brought bailiffs as his plus one.",
            "critical_failure": "The cake is repossessed on your watch, and guess who had signed for it.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Send a card and stay in",
            "description": "He's your loan, not your life.",
            "critical_success": "He frames your card above the fireplace, between the interest tables. A sweet note comes back.",
            "success": "He sends you a slice of cake in an envelope. Very civil.",
            "mild_success": "He's a bit hurt but understands. Loans are used to being avoided.",
            "mild_failure": "He comes round in his wedding suit to show you the photos. All of them.",
            "failure": "He starts sending statements again, without the little drawings.",
            "critical_failure": "Clive takes it very badly and reviews your repayment plan the same evening.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS", "happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
