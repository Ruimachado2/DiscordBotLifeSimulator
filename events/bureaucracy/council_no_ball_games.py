# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_council_no_ball_games [bureaucracy/after_council_no_ball_games.py]: start_a_quiet_game_of_catch on a win (in 2 to 8 days)
#   after_council_no_ball_games_badly [bureaucracy/after_council_no_ball_games_badly.py]: start_a_quiet_game_of_catch on a loss (in 2 to 8 days)
# --- End of story links ---

# A new sign on the green

EVENT = {
    "id": "council_no_ball_games",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Council Says No",
    "description": "The council has put up a sign on the little green: NO BALL GAMES. Underneath, in smaller letters, no hoops, no kites, no 'excessive strolling'.",
    "options": [
        {
            "label": "Stroll far too much",
            "key": "stroll_excessively",
            "description": "Right in front of it.",
            "critical_success": "Half the town joins you. The sign is down by sunset and Mayor {mayor} strolls the last lap with you.",
            "success": "A long, shameless, delightful stroll. Nobody stops you.",
            "mild_success": "You manage a medium stroll with one big, extra twirl.",
            "mild_failure": "A warden times you with a stopwatch and tuts.",
            "failure": "You're asked to walk with more purpose.",
            "critical_failure": "You overdo it and can't feel your feet. The warden has to give you a lift home on a trolley.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
        },
        {
            "label": "Object at the town hall",
            "description": "In writing, with diagrams.",
            "critical_success": "The council apologises, removes the sign and asks you to check the wording of all the others.",
            "success": "The sign is taken down. Children appear with balls from nowhere.",
            "mild_success": "Kites are allowed again, on still days.",
            "mild_failure": "The council adds a line to the sign, banning diagrams.",
            "failure": "Your objection is rejected for arriving on the wrong colour paper.",
            "critical_failure": "A second, bigger sign goes up, and it's about you.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
        },
        {
            "label": "Start a quiet game of catch",
            "description": "With a rolled-up sock. Is that a ball?",
            "critical_success": "The warden asks to join in. It turns into the best afternoon anyone's had all year.",
            "success": "A sock is not a ball. You've checked. Nobody can touch you.",
            "mild_success": "A short game before the sock unrolls.",
            "mild_failure": "The sock lands in the warden's flask.",
            "failure": "The warden rules that it is, legally, a ball, and keeps it.",
            "critical_failure": "The sock breaks the sign, somehow. There's a very long form for that.",
            "conduct": "selfish",
            "effects": {"happiness": "+M"},
        },
        {
            "label": "Sit and read the sign",
            "description": "All of it.",
            "critical_success": "At the very bottom it says the whole thing expired years ago. You tell everyone and are carried round the green.",
            "success": "A peaceful sit. Sitting isn't banned yet.",
            "mild_success": "You sit until the bench gets damp.",
            "mild_failure": "The last line bans reading the sign for more than a minute.",
            "failure": "A man comes to add 'no sitting', and waits for you to move.",
            "critical_failure": "You're still there when they paint the railings, and you're painted with them.",
            "effects": {"stress": "-M"},
        },
    ],
}
