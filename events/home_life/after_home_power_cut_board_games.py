# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_power_cut_board_games [home_life/power_cut_board_games.py]: tell_ghost_stories on a win (in 2 to 8 days)
# May book:
#   then_home_power_cut_board_games [home_life/then_home_power_cut_board_games.py]: tell_a_brand_new_one on a win (in 2 to 8 days)
# --- End of story links ---

# Follows home_power_cut_board_games, when "tell_ghost_stories" went well.

EVENT = {
    "id": "after_home_power_cut_board_games",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_power_cut_board_games",
        "option": "tell_ghost_stories",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "One More Story",
    "description": "Your ghost story in the power cut went round the street. Now a small group of neighbours is on the step with candles, **asking for another one**, with all the lights on.",
    "options": [
        {
            "label": "Tell a brand new one",
            "description": "Better than the last.",
            "critical_success": "It's so good that the neighbours refuse to leave and someone brings a trifle.",
            "success": "A good scary story. Gasps in all the right places.",
            "mild_success": "A decent tale with a slightly saggy middle.",
            "mild_failure": "With the lights on, it's mostly about a draughty cupboard.",
            "failure": "You forget where you are and the ghost changes name three times.",
            "critical_failure": "You frighten yourself so badly that you have to sleep on a neighbour's sofa.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "standing": {"critical_success": {"neighbours": "+2"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Charge at the door",
            "description": "Art must eat.",
            "critical_success": "You pack the house and the hat comes back full of money.",
            "success": "A tidy little audience pays up cheerfully.",
            "mild_success": "A few coins, and one button.",
            "mild_failure": "Most of them listen from outside the window for free.",
            "failure": "They want their money back at the ending.",
            "critical_failure": "You're accused of profiting from fear and have to return everything, plus biscuits, plus a sum for 'distress'.",
            "critical_failure_effects": {"social": -25},
            "money_lost": {"critical_failure": -60},
            "effects": {"happiness": "+S", "money": "+M"},
            "failure_effects": {"social": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Let them tell one",
            "description": "Put your feet up.",
            "critical_success": "Their stories are marvellous, and you learn far more about the street than you should.",
            "success": "A lovely night of other people doing the work.",
            "mild_success": "One goes on a bit, but it's cosy.",
            "mild_failure": "The story is about parking.",
            "failure": "It is a true story about your own hedge.",
            "critical_failure": "The last tale is so dreadful that you sleep with every light on.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
