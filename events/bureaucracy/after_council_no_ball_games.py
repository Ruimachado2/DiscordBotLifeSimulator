# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_no_ball_games [bureaucracy/council_no_ball_games.py]: start_a_quiet_game_of_catch on a win (in 2 to 8 days)
# May book:
#   then_council_no_ball_games [bureaucracy/then_council_no_ball_games.py]: captain_a_team on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows council_no_ball_games, when "start_a_quiet_game_of_catch" went well.

EVENT = {
    "id": "after_council_no_ball_games",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_no_ball_games",
        "option": "start_a_quiet_game_of_catch",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Sock League",
    "description": "Your **sock game of catch under the No Ball Games sign** has caught on. There are now sock teams on the green, and they want you to sort out the rules.",
    "options": [
        {
            "label": "Draw up a rulebook",
            "description": "On the back of an envelope",
            "critical_success": "Your rules are so elegant that the whole green falls quiet in admiration. You're president for ever.",
            "success": "Clear rules, happy players, not a ball in sight.",
            "mild_success": "Good enough, apart from the bit about left socks.",
            "mild_failure": "Nobody can follow section four.",
            "failure": "A dispute about ankle socks splits the league.",
            "critical_failure": "The council reads your rulebook and finds the word 'ball' in it nine times.",
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Captain a team",
            "description": "Glory awaits",
            "critical_success": "A catch behind your back at the very last second. You're carried round the green.",
            "success": "A hard game, a sweet win.",
            "mild_success": "A draw, and everyone gets squash.",
            "mild_failure": "You drop the sock at the vital moment.",
            "failure": "You collide with the other captain.",
            "critical_failure": "You dive spectacularly into the sign and twist your ankle.",
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Sell matching socks",
            "description": "Kit for every team",
            "critical_success": "You sell out by lunch and the teams look magnificent.",
            "success": "A tidy little profit.",
            "mild_success": "You sell a few pairs and keep warm with the rest.",
            "mild_failure": "Everyone brings their own.",
            "failure": "The dye runs and you're giving money back.",
            "critical_failure": "The entire stock turns out to be single socks, all left.",
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-M"},
        },
    ],
}
