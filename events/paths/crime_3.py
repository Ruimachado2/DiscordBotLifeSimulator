# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   path_crime_2 [paths/crime_2.py]: any option (in 5 to 12 days)
# --- End of story links ---

# The crime path, part 3 of 3.

EVENT = {
    "id": "path_crime_3",
    "followup_only": True,
    "once": True,
    "after": {"event": "path_crime_2", "in_days": [5, 12]},
    "conditions": {"flags": ["path_crime"]},
    "title": "The Big One",
    "description": "Big Lenny wants you to be in charge of **the whole gang and its van**. First, the job nobody's managed: stealing the vicar's raffle prizes.",
    "options": [
        {
            "label": "Do it Lenny's way",
            "key": "do_it_by_the_book",
            "description": "The usual plan.",
            "critical_success": "In, out, and every prize is a good one. The van is yours.",
            "success": "It goes to plan. You're the boss.",
            "mild_success": "You get the bath salts. It counts.",
            "mild_failure": "You get the sherry and drop it.",
            "failure": "The raffle was drawn last week.",
            "critical_failure": "You win the raffle, live, while robbing it.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+XL", "stress": "+M"},
            "failure_effects": {"stress": 15},
            "sets": {"flags": ["path_crime_top"]},
        },
        {
            "label": "Buy all the raffle tickets",
            "description": "Legal, technically.",
            "critical_success": "You win everything, honestly, and the gang call it genius.",
            "success": "You win most of it. Lenny is impressed.",
            "mild_success": "You win the tinned fruit.",
            "mild_failure": "The draw is rigged, by somebody else.",
            "failure": "You win nothing at all.",
            "critical_failure": "You're seen buying them, and the gang think you've turned honest.",
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["path_crime_top"]},
        },
        {
            "label": "Walk away from all this",
            "description": "The other doors stay shut.",
            "critical_success": "They give you a send-off so good you keep the presents.",
            "success": "A clean break, and a good night's sleep.",
            "mild_success": "They let you go, sulkily.",
            "mild_failure": "You leave, but forget your coat and have to go back.",
            "failure": "It takes four meetings before you're allowed to leave.",
            "critical_failure": "They take it badly and follow you about for a week.",
            "choice_sets": {"flags": ["-path_crime"]},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
