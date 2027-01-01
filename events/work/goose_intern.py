# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   work_goose_intern_reference [work/intern_reference.py]: mentor_him_properly on a win (in 8 to 20 days), if its conditions hold
# --- End of story links ---

# The New Intern Is a Goose

EVENT = {
    "id": "work_goose_intern",
    "faction": "geese",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The New Intern Is a Goose",
    "description": (
        "The new intern started on Monday. He is a goose. Nobody knows who hired him. He "
        "has a blue lanyard, a laptop and a desk in the corner, and he's already hissed at "
        "Accounts twice.\n\n"
        "Your manager says you're 'his mentor now'. The goose is staring at your sandwich."
    ),
    "options": [
        {
            "label": "Mentor him properly",
            "description": "Every goose deserves a fair start.",
            "critical_success": "The goose blossoms into the best employee the company has ever had, and credits you in his speech when he becomes Director.",
            "success": "The goose learns spreadsheets in a week. Your manager is impressed with your coaching and gives you a raise.",
            "mild_success": "The goose learns to answer the phone. He just honks into it, but clients seem to like it, and you get a small raise.",
            "mild_failure": "The goose eats the training manual. Then your notes. Then your pen.",
            "failure": "The goose does not take feedback well. You spend the afternoon on top of a filing cabinet.",
            "critical_failure": "The goose files a complaint about your mentoring. Somehow, the complaint is very well written.",
            "performance_lost": {"critical_failure": "-XS"},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"income": "+2"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Give him your sandwich",
            "conduct": "kind",
            "description": "Appeasement. It works on most managers.",
            "critical_success": "The goose accepts the sandwich and becomes your loyal bodyguard. Nobody in Accounts will ever cross you again.",
            "success": "The goose eats the sandwich and nods. You are now under his protection. Colleagues treat you with new respect.",
            "mild_success": "The goose takes the sandwich and leaves you alone. You're hungry, but unbitten.",
            "mild_failure": "The goose eats the sandwich and then looks at your crisps. This is going to be a long year.",
            "failure": "The goose eats the sandwich, the wrapper and your lunchbox, then hisses for dessert.",
            "critical_failure": "The goose decides you are now his food supplier. He follows you home. He waits by your door each morning.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Report him to HR",
            "description": "This is clearly a goose.",
            "critical_success": "HR investigate and find the goose was hired by mistake instead of a Mr Goossens. Mr Goossens is lovely. The goose goes to a nice pond.",
            "success": "HR moves the goose to Marketing, where he fits in perfectly. Your desk is safe again.",
            "mild_success": "HR agrees he's a goose but says there's 'no policy on geese'. They write one. It takes months.",
            "mild_failure": "HR says it's discriminatory to call him a goose. You have to do a training course.",
            "failure": "Turns out the goose is the CEO's nephew. You're moved to the desk next to him, permanently.",
            "critical_failure": "The goose is promoted to Head of HR the same afternoon. His first act is to open a file on you, and word reaches the rest of the flock.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "critical_failure_sets": {"flags": ["wanted_geese"]},
        },
        {
            "label": "Challenge him for the corner desk",
            "description": "There's only room for one alpha in this office.",
            "critical_success": "You honk louder than any goose in history. He bows his head and gives up the desk. The office calls you 'the Goose Whisperer'.",
            "success": "After a tense stand-off by the photocopier, the goose backs down. The window desk is yours.",
            "mild_success": "You win the desk, but lose a sleeve. The goose keeps it as a trophy.",
            "mild_failure": "The goose flaps once and you fall over a chair. He takes your desk as well.",
            "failure": "The goose chases you round the office for twenty minutes, then down the stairs, then out into the car park.",
            "critical_failure": "The goose has been training for this all his life. You never stood a chance.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Pecked to death by an overachieving intern",
            "money_lost": {"mild_success": "-XS"},
        },
        {
            "label": "Wear the Crown of the Goose King",
            "description": "To the office. On a Tuesday.",
            "critical_success": "The intern takes one look, bows to the floor and does all your work for a month, beautifully.",
            "success": "The intern bows. You have never had such a polite colleague.",
            "mild_success": "He bows, then eyes the crown. He files your paperwork meanwhile.",
            "mild_failure": "He bows. So does the car park full of geese outside, loudly, all day.",
            "failure": "He wants to know how you got it. So do his relatives.",
            "critical_failure_effects": {"stress": 40},
            "critical_failure": "He honks once. Forty geese answer. The office is evacuated.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "flags": [
                    "item_goose_crown",
                ],
            },
        },
    ],
}
