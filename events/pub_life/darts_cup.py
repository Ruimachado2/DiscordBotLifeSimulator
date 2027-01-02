# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_county_darts [pub_life/county_darts.py]: play_your_own_game on a big win (in 2 to 7 days)
# --- End of story links ---

# Follows bringing the county cup home.

EVENT = {
    "id": "pub_darts_cup",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "pub_county_darts",
        "option": "play_your_own_game",
        "outcome": "big_win",
        "in_days": [2, 7],
    },
    "once": True,
    "title": "Your Week With the Cup",
    "description": "The county cup you helped bring home goes round the team, a week each. The large, quiet woman has put it on your table. It's dented, enormous and yours until Sunday.",
    "options": [
        {
            "label": "Polish it",
            "description": "Make it gleam.",
            "critical_success": "Under the grime is a second engraving and, in the bottom, a fold of notes nobody has missed since the floods.",
            "success": "It comes up beautifully. She looks in it, nods and fixes her fringe.",
            "mild_success": "You polish one handle. It shows up the rest.",
            "mild_failure": "The polish turns it a faint green.",
            "failure": "A handle comes off in your hand.",
            "critical_failure": "You polish the engraving clean away.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Show it off round the village",
            "description": "In a wheelbarrow if need be.",
            "critical_success": "The next village comes out to look, and buys you a drink through gritted teeth.",
            "success": "Everyone wants a go at lifting it.",
            "mild_success": "A polite crowd of three, and a dog.",
            "mild_failure": "Somebody drops a chip in it.",
            "failure": "You leave it on the bus and chase it two stops.",
            "critical_failure": "The next village borrows it for a look and you have to go and beg.",
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Use it as a soup pot",
            "key": "use_it_as_a_soup_tureen",
            "description": "It's the right size.",
            "critical_success": "The finest soup ever served, and the whole team asks to come back next week.",
            "success": "A handsome supper with a story to it.",
            "mild_success": "The soup tastes faintly of metal.",
            "mild_failure": "It takes all your pans to fill it halfway.",
            "failure": "It leaks. The tablecloth is ruined.",
            "critical_failure": "She walks in as you're ladling. Not a word, for a very long time.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
