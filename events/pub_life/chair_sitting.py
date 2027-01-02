# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_chair_by_the_fire [pub_life/chair_by_the_fire.py]: any option on a win (in 4 to 10 days)
# --- End of story links ---

# Keeping It Warm

EVENT = {
    "id": "pub_chair_sitting",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Keeping It Warm",
    "description": "The old regular in the mustard-yellow cardigan is off to his sister's for a fortnight. He has looked round the whole pub and, after a long silence, asked you to look after his chair.",
    "after": [
        {
            "event": "pub_chair_by_the_fire",
            "option": "hold_your_ground",
            "outcome": "win",
            "in_days": [
                4,
                10,
            ],
        },
        {
            "event": "pub_chair_by_the_fire",
            "option": "give_it_up_with_a_bow",
            "outcome": "win",
            "in_days": [
                4,
                10,
            ],
        },
        {
            "event": "pub_chair_by_the_fire",
            "option": "challenge_him_at_dominoes",
            "outcome": "win",
            "in_days": [
                4,
                10,
            ],
        },
    ],
    "options": [
        {
            "label": "Guard it with your life",
            "description": "Nobody sits.",
            "critical_success": "He returns to find it warm and untouched, and gives you the cardigan off his own back.",
            "success": "Nobody but you sits in it. He nods, which from him is like a medal.",
            "mild_success": "One stranger perched on the arm. You'll not mention it.",
            "mild_failure": "You nodded off and woke under a stag party.",
            "failure": "A visitor sat in it while you were at the bar. It's all round the village.",
            "critical_failure": "It catches a spark and you're buying a chair.",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Rent it out by the half hour",
            "description": "He need never know.",
            "critical_success": "You do great business, and he never finds out. You're a small business legend.",
            "success": "You make nice extra money from tourists.",
            "mild_success": "A few coins, and one awkward question.",
            "mild_failure": "Your only customer spills gravy on the cushion.",
            "failure": "He has a friend who keeps notes.",
            "critical_failure": "He comes home early, to a queue.",
            "effects": {
                "money": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "failure_effects": {
                "social": "-M",
            },
        },
        {
            "label": "Put a coat on it",
            "description": "Good enough.",
            "critical_success": "The coat is so forbidding that nobody dares. He asks to borrow it.",
            "success": "The coat does the job. You have your evenings back.",
            "mild_success": "The coat is moved once, respectfully.",
            "mild_failure": "The coat is moved and someone sits.",
            "failure": "The coat goes missing with your keys in it.",
            "critical_failure": "The pub thinks the coat is him and worries for a week, and then blames you.",
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
