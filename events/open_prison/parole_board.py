# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   prison_parole_board [open_prison/parole_board.py]: any option except ask_to_stay_for_the_jam_season on a loss (in 2 days); ask_to_stay_for_the_jam_season (in 3 days)
# May book:
#   prison_parole_board [open_prison/parole_board.py]: any option except ask_to_stay_for_the_jam_season on a loss (in 2 days); ask_to_stay_for_the_jam_season (in 3 days), if its conditions hold
# --- End of story links ---

# The honest way out: opens after a few days, then turns up often.

EVENT = {
    "id": "prison_parole_board",
    "title": "The Parole Board",
    "place": "open_prison",
    "weight": 8,
    "conditions": {"days_away": {"min": 3}},
    "description": "The parole board, the people who decide if you can go home, sits at a long table: Governor Thrupp, a vicar and a goose with a folder. There's one chair in front of them. It's a deckchair.\n\n'Well,' says the governor. 'Have we learnt anything?' The goose turns a page.",
    "options": [
        {
            "label": "Say what you've really learnt",
            "description": "It isn't much, but it's true.",
            "critical_success": "There's a silence. The vicar blows his nose, and the goose closes its folder. 'Off you go,' says the governor, and has to look out of the window.",
            "success": "You say it plainly. They stamp the form, and you walk out through the gate that was open all along.",
            "mild_success": "They discuss you for a while in front of you, then let you go with some jam.",
            "mild_failure": "The goose asks for an example. You haven't one ready.",
            "failure": "You've mostly learnt about damsons. They'd like you to learn a bit more.",
            "critical_failure": "You thank them for the best week of your life. They feel you should have another.",
            "conduct": "honest",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["served_time", "-tunnel_started"]},
            "failure_followup": {"event": "prison_parole_board", "in_days": 2},
        },
        {
            "label": "Fold the deckchair",
            "description": "No words. Just the chair.",
            "critical_success": "One movement. It clicks. The board rises to its feet. You're free, and you may keep your spoon.",
            "success": "It takes two goes, and it stays folded. They let you out before it changes its mind.",
            "mild_success": "It's folded, in a way. They'd like you to go before it unfolds.",
            "mild_failure": "It folds, but round your arm. You're asked back tomorrow, with the chair.",
            "failure": "It bites the vicar.",
            "critical_failure": "It takes four warders to get you out of it. The goose writes for quite some time.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"place": "home", "flags": ["served_time", "-tunnel_started"]},
            "failure_followup": {"event": "prison_parole_board", "in_days": 2},
        },
        {
            "label": "Present clause nine",
            "description": "Biscuit found it for you.",
            "critical_success": "The goose reads clause nine, puts down its pen and bows to an absent dog. You're released with a full pardon and a small tart.",
            "success": "They look it up. They look at each other. They open the gate.",
            "mild_success": "They agree it does say that, and that nobody has read it since 1911. Out you go.",
            "mild_failure": "They've found a clause ten.",
            "failure": "You've brought the kennel receipt instead.",
            "critical_failure": "Clause nine turns out to be about drains. You're put in charge of the drains.",
            "conditions": {
                "happened": [
                    {
                        "event": "prison_visiting_day",
                        "option": "go_through_the_paperwork_together",
                        "outcome": "win",
                    }
                ]
            },
            "difficulty": "easy",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+S"},
            "sets": {"place": "home", "flags": ["served_time", "-tunnel_started"]},
            "failure_followup": {"event": "prison_parole_board", "in_days": 2},
        },
        {
            "label": "Ask to stay for the jam season",
            "description": "Some people have a calling.",
            "critical_success": "Governor Thrupp has waited thirty years for someone to ask. You're given the big spoon, a small wage and her own recipe.",
            "success": "You're given a proper apron. There are worse places to be than among damsons.",
            "mild_success": "They let you stay, and wonder about you.",
            "mild_failure": "They say it isn't a hotel. It does have better towels than one.",
            "failure": "The goose thinks you're up to something, and says so at length.",
            "critical_failure": "Somebody writes on your record that you like it here. Nobody knows what to do with you now.",
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"stress": "+S"},
            "followup": {"event": "prison_parole_board", "in_days": 3},
            "failure_followup": {"event": "prison_parole_board", "in_days": 3},
        },
    ],
}
