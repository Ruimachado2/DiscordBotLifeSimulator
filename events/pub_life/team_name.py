# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pub_rival_table [pub_life/rival_table.py]: a_dreadful_pun on a big win (in 2 days)
# --- End of story links ---

# Name That Team

EVENT = {
    "id": "pub_team_name",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Name That Team",
    "description": "You've been roped into a quiz team at the Drowned Ferret. The sheet needs a team name, and the last one was disqualified on grounds of taste.",
    "options": [
        {
            "label": "A dreadful pun",
            "description": "Quizteama Aguilera and friends.",
            "critical_success": "The whole pub groans, then applauds. You win the round, the quiz and a free packet of crisps.",
            "success": "The pun lands and your team wins by a point.",
            "mild_success": "A mild groan and a respectable third place.",
            "mild_failure": "Three other teams have the same pun.",
            "failure": "The quizmaster refuses to read it out and docks a point.",
            "critical_failure": "The pun is about the quizmaster's wife. You come last, forcibly.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Something intimidating",
            "description": "The Brain Reapers.",
            "critical_success": "Rivals weep before question one. You win by a mile and can't stop mentioning it.",
            "success": "A fearsome name and a strong finish.",
            "mild_success": "You frighten one team of pensioners, who beat you anyway, narrowly.",
            "mild_failure": "Nobody is frightened. A man laughs into his mild.",
            "failure": "You score two, both on the picture round.",
            "critical_failure": "You score nothing. The Brain Reapers are still discussed at the bar.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": "-M"},
            "critical_success_sets": {"flags": ["mood_insufferable"]},
        },
        {
            "label": "Just your own names",
            "description": "No fuss.",
            "critical_success": "Honest and humble, you sweep every round and the pot is yours.",
            "success": "A tidy, pleasant evening and a decent score.",
            "mild_success": "Mid-table, and one of your names was spelt wrong.",
            "mild_failure": "The quizmaster reads your full names slowly and people snigger.",
            "failure": "An old debtor hears your name and follows you to the bar.",
            "critical_failure": "Your names go up on the wall of shame for confidently answering 'Belgium' to everything.",
            "difficulty": "easy",
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
